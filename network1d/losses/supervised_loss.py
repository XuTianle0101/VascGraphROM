import torch as th


def mse(input, target, mask=None):
    """Mean squared error with optional elementwise mask."""
    if mask is None:
        return ((input - target) ** 2).mean()
    return (mask * (input - target) ** 2).mean()


def mae(input, target, mask=None):
    """Mean absolute error with optional elementwise mask."""
    if mask is None:
        return th.abs(input - target).mean()
    return (mask * th.abs(input - target)).mean()
