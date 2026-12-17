"""Learner `mosquito_moment_matching_minn` (S08; professor 10 Dec §4; DECISIONS D1, G3, P18): MINN for the mean and variance of
the aquatic A and adult M numbers h days ahead, by moment matching against the S08 path bank.
Network inputs: start day, temperature state, (C - A0)/(0.02 C), M0/(4C), s/h; mean = x0 + s*(...)*scale, variance =
s*softplus(...)*scale^2; loss = ((mean - sample mean)/w_s)^2 + (log variance - log sample variance - 1/(K-1))^2.
Code moved unchanged from research_steps/S08_minn_mosquito/step_code.py (make, predict, train) on 16 Dec 2026 (DECISIONS P41)."""
import time
import numpy as np
from plugins.registry import register
from plugins.learner.base import MosquitoLearner

@register('learner', 'mosquito_moment_matching_minn')
class MosquitoMomentMatchingMinn(MosquitoLearner):
    """MINN mean and variance of A and M for the temperature + mosquito model (moment matching)."""
    ADDED = '2026-12-13 (S08); plug-in 2026-12-16'
    SOURCE = 'professor 10 Dec §4 (weather in -> mosquito population out); DECISIONS D1, G3, P18'

    def make(self, view, mc, layers=None):
        import torch
        seq = []; n_in = 7
        for _ in range(layers or mc['layers']): seq += [torch.nn.Linear(n_in, mc['width']), torch.nn.Tanh()]; n_in = mc['width']
        return torch.nn.Sequential(*seq, torch.nn.Linear(n_in, 4))

    def predict(self, view, net, ids, s):
        import torch
        S = view['mosquito_start_states']; B = view['path_bank']; h = S['h']; scale = B['scale']
        o = net(torch.cat([S['feats'][ids], (s / h).unsqueeze(1)], 1)); sp = torch.nn.functional.softplus
        mean = S['X0t'][ids] + s.unsqueeze(1) * o[:, :2] * scale; var = s.unsqueeze(1) * sp(o[:, 2:]) * scale ** 2
        return mean, var

    def train(self, view, mc, run_id, layers=None):
        import torch
        S = view['mosquito_start_states']; B = view['path_bank']; h = S['h']; tr_idx = S['tr_idx']
        mean_b, var_b, scale_s = B['mean_b'], B['var_b'], B['scale_s']
        torch.manual_seed(run_id); net = self.make(view, mc, layers); t_s = time.time()
        opt = torch.optim.Adam(net.parameters(), lr=mc['lr']); sch = torch.optim.lr_scheduler.MultiStepLR(opt, [int(0.6 * mc['iters'])], 0.1)
        for it in range(mc['iters']):
            ids = torch.tensor(np.random.default_rng(run_id * 100000 + it).choice(tr_idx, mc['batch']))
            sd = torch.randint(1, h + 1, (mc['batch'],)); s = sd.double()
            mean, var = self.predict(view, net, ids, s)
            w = scale_s[sd - 1]                                                         # each day s measured on its own scale
            # mean: error measured in units of the typical spread of that day; spread: log-variance error, with the
            # small-sample correction E[log s^2] = log var - 1/(K-1) (K paths), so the network learns log var itself
            loss = ((((mean - mean_b[sd - 1, ids]) / w) ** 2).mean()
                    + ((torch.log(var) - torch.log(var_b[sd - 1, ids].clamp(min=1e-12)) - 1.0 / (mc['k_paths'] - 1)) ** 2).mean())
            opt.zero_grad(); loss.backward(); opt.step(); sch.step()
        return net, {'run': run_id, 'seconds': time.time() - t_s, 'final loss': loss.item()}
