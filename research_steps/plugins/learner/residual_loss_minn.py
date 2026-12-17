"""Learner `residual_loss_minn`: the professor's 7 Dec loss (S07 Part A; docs/09).
loss = model part (equation residual at random times s) + start part (output = start state at s = 0)
       + lambda * data part (daily mean, max, min at t0 + h vs the real data, training days only).
The network output is the state at t0 + s (y0 + net(...)); it predicts the expected value. Training code moved unchanged
from research_steps/S07_minn_temperature/step_code.py on 16 Dec 2026 (DECISIONS P41)."""
import numpy as np
from plugins.registry import register
from plugins.learner.base import TemperatureLearner, build, features

@register('learner', 'residual_loss_minn')
class ResidualLossMinn(TemperatureLearner):
    """MINN with the 7 Dec loss: equation residual + start + lambda x data (expected value at t0 + h)."""
    KIND = 'expected_value'
    PROVIDES = ['predicted_state']
    ADDED = '2026-12-07 (notebooks/05_minn_residual_temperature); S07 Part A 2026-12-13; plug-in 2026-12-16'
    SOURCE = "professor's 7 Dec loss (docs/09); DECISIONS C2"

    def fit_predict(self, view, mc, h, lam, run_id):
        import torch
        P = view['minn_problem']; track, Yt, idx, OBS, train_days, targets = P.track, P.Yt, P.idx, P.OBS, P.train_days, P.targets
        torch.manual_seed(run_id); rng = np.random.default_rng(run_id)
        net = build(torch, track, mc['width'], mc['layers'], 2)
        model = lambda t0, y0, s: y0 + net(features(torch, track, t0, y0, s, h))
        opt = torch.optim.Adam(net.parameters(), lr=mc['lr']); sch = torch.optim.lr_scheduler.MultiStepLR(opt, [int(0.6 * mc['iters'])], 0.1)
        data_days = idx[train_days[idx + h] & train_days[idx]]
        for it in range(mc['iters']):
            st = idx[rng.integers(0, len(idx), mc['batch'])]
            t0 = torch.tensor(np.repeat(st, mc['n_col']), dtype=torch.float64); y0 = Yt[np.repeat(st, mc['n_col'])]
            s = (torch.rand(len(t0)) * h).requires_grad_(True); Y = model(t0, y0, s)
            d1 = torch.autograd.grad(Y[:, 0].sum(), s, create_graph=True)[0]; d2 = torch.autograd.grad(Y[:, 1].sum(), s, create_graph=True)[0]
            rhs = track.drift(t0 + s, Y, torch)
            loss = ((d1 - rhs[:, 0]) ** 2).mean() + ((d2 - rhs[:, 1]) ** 2).mean()
            ts = torch.tensor(st, dtype=torch.float64)
            loss = loss + ((model(ts, Yt[st], torch.zeros(len(st))) - Yt[st]) ** 2).sum(1).mean()
            if lam > 0:
                jd = data_days[rng.integers(0, len(data_days), mc['batch'])]; td = torch.tensor(jd, dtype=torch.float64)
                Ye = model(td, Yt[jd], torch.full((len(jd),), float(h))); base = torch.tensor(targets(0 * jd, 0 * jd, jd + h)[:, 0])
                pe = torch.stack([base + Ye[:, 0], base + Ye[:, 0] + Ye[:, 1], base + Ye[:, 0] - Ye[:, 1]], 1)
                loss = loss + lam * ((pe - torch.tensor(OBS[jd + h])) ** 2).sum(1).mean()
            opt.zero_grad(); loss.backward(); opt.step(); sch.step()
        with torch.no_grad():
            Ye = model(torch.tensor(P.t0n), Yt[idx], torch.full((len(idx),), float(h))).numpy()
        return {'state': Ye}
