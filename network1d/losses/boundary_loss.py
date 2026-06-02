import torch as th


def boundary_weight_mask(graph, next_steps, coefficient=100):
    """Build the historical inlet/outlet supervised-loss weighting mask."""
    mask = th.ones(next_steps[:, :, 0].shape, device=next_steps.device)
    inmask = graph.ndata['inlet_mask'].bool()
    outmask = graph.ndata['outlet_mask'].bool()
    mask[inmask, 0] = mask[inmask, 0] * coefficient
    mask[outmask, 0] = mask[outmask, 0] * coefficient
    mask[outmask, 1] = mask[outmask, 1] * coefficient
    return mask
