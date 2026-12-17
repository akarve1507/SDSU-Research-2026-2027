"""Learner `moment_equation_minn` (S07 Part B, method 1; docs/11): the network is forced to satisfy the moment equations
dm/dt = a + k m,  dv/dt = 2 k v + sigma^2 (and the same for eps_d) at random times s. Loss moved unchanged from S07 (16 Dec 2026)."""
from plugins.registry import register
from plugins.learner._moments_common import MomentLearner

@register('learner', 'moment_equation_minn')
class MomentEquationMinn(MomentLearner):
    """MINN for mean and variance, Method 1: residuals of the moment equations (equation forcing)."""
    ADDED = '2026-12-11 (notebooks/07_minn_moments_temperature); S07 Part B 2026-12-13; plug-in 2026-12-16'
    SOURCE = 'professor 10 Dec (mean and spread; SPINODE idea); docs/11 Method 1'

    def loss(self, torch, P, model, t0, y0, mc, h, gen, steps_B):
        track, sig = P.track, P.track.sig
        t0r = t0.repeat_interleave(mc['n_col']); y0r = y0.repeat_interleave(mc['n_col'], 0)
        s = (torch.rand(len(t0r)) * h).requires_grad_(True); a1, b1, a2, b2 = model(t0r, y0r, s)
        d = lambda q: torch.autograd.grad(q.sum(), s, create_graph=True)[0]
        a, k = track.ak(t0r + s, torch); rd, ed = track.p['r_d'], track.p['eps_d_bar']
        res = [d(a1) - (a + k * a1), (d(b1) - (2 * k * b1 + sig[0] ** 2)) / sig[0] ** 2,
               d(a2) - rd * (ed - a2), (d(b2) - (-2 * rd * b2 + sig[1] ** 2)) / sig[1] ** 2]
        return sum((r ** 2).mean() for r in res)
