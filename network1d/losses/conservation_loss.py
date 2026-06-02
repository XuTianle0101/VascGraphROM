import torch as th


def branch_flow_variance_loss(graph, flowrate):
    """Penalize flowrate variation within each branch id."""
    branch_id = graph.ndata['branch_id'].long().view(-1)
    loss = th.tensor(0.0, device=flowrate.device)
    count = 0
    for bid in th.unique(branch_id):
        idxs = branch_id == bid
        if th.sum(idxs) > 1:
            cur_flow = flowrate[idxs]
            loss = loss + th.mean((cur_flow - th.mean(cur_flow)) ** 2)
            count = count + 1
    if count == 0:
        return loss
    return loss / count


def zero_conservation_loss(reference):
    """No-op conservation term for configs that disable physics losses."""
    return th.tensor(0.0, device=reference.device)
