"""Learner `moment_matching_minn` (S07 Part B, method 2; docs/11): the network matches the sample mean and variance of
k_paths random model paths with dW from each start day. Loss moved unchanged from S07 (16 Dec 2026)."""
from plugins.registry import register
from plugins.learner._moments_common import MomentLearner
from plugins.learner.base import paths

@register('learner', 'moment_matching_minn')
class MomentMatchingMinn(MomentLearner):
    """MINN for mean and variance, Method 2: match the sample moments of random paths (moment matching)."""
    ADDED = '2026-12-11 (notebooks/07_minn_moments_temperature); S07 Part B 2026-12-13; plug-in 2026-12-16'
    SOURCE = 'professor 10 Dec (mean and spread; SPINODE idea); docs/11 Method 2'

    def loss(self, torch, P, model, t0, y0, mc, h, gen, steps_B):
        track, sig = P.track, P.track.sig
        Pp = paths(torch, track, t0, y0, h, steps_B, mc['k_paths'], gen)[1:]
        mh, vh = Pp.mean(2), Pp.var(2, unbiased=True)
        s = (torch.arange(1, steps_B + 1) * h / steps_B).repeat_interleave(len(t0))
        a1, b1, a2, b2 = model(t0.repeat(steps_B), y0.repeat(steps_B, 1), s)
        return (((a1 - mh[..., 0].reshape(-1)) ** 2).mean() + ((a2 - mh[..., 1].reshape(-1)) ** 2).mean()
                + (((b1 - vh[..., 0].reshape(-1)) / sig[0] ** 2) ** 2).mean() + (((b2 - vh[..., 1].reshape(-1)) / sig[1] ** 2) ** 2).mean())
