"""Shared training loop of the two moment learners (S07 Part B; docs/11), moved unchanged from S07 on 16 Dec 2026.
The network outputs the mean and the variance of (y1, eps_d) at t0 + s: mean = y0 + s * out, variance = s * softplus(out) * sigma^2,
so at s = 0 the mean is the start state and the variance is 0. Each learner gives only its loss."""
import numpy as np
from plugins.learner.base import TemperatureLearner, build, features

class MomentLearner(TemperatureLearner):
    KIND = 'moments'
    PROVIDES = ['predicted_mean', 'predicted_variance']
    EXTRA_FILES = ['learner/_moments_common.py']

    def loss(self, torch, P, model, t0, y0, mc, h, gen, steps_B):
        raise NotImplementedError

    def fit_predict(self, view, mc, h, method, run_id):
        import torch
        P = view['minn_problem']; track, Yt, idx, n, sig = P.track, P.Yt, P.idx, P.n, P.track.sig
        steps_B = {1: 24, 7: 28}.get(h, 4 * h)
        torch.manual_seed(run_id); gen = torch.Generator().manual_seed(1000 + run_id)
        net = build(torch, track, mc['width'], mc['layers'], 4)
        def model(t0, y0, s):
            o = net(features(torch, track, t0, y0, s, h)); sp = torch.nn.functional.softplus
            return y0[:, 0] + s * o[:, 0], s * sp(o[:, 2]) * sig[0] ** 2, y0[:, 1] + s * o[:, 1], s * sp(o[:, 3]) * sig[1] ** 2
        opt = torch.optim.Adam(net.parameters(), lr=mc['lr']); sch = torch.optim.lr_scheduler.MultiStepLR(opt, [int(0.6 * mc['iters'])], 0.1)
        for it in range(mc['iters']):
            st = torch.randint(0, n - h, (mc['batch'],)); t0, y0 = st.double(), Yt[st]
            loss = self.loss(torch, P, model, t0, y0, mc, h, gen, steps_B)
            opt.zero_grad(); loss.backward(); opt.step(); sch.step()
        with torch.no_grad():
            q = [x.numpy() for x in model(torch.tensor(P.t0n), Yt[idx], torch.full((len(idx),), float(h)))]
        return {'mean': np.stack([q[0], q[2]], 1), 'var': np.stack([q[1], q[3]], 1)}
