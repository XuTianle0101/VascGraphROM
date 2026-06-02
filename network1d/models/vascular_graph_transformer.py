from network1d.models.meshgraphnet import MeshGraphNet


class VascularGraphTransformer(MeshGraphNet):
    """Experimental architecture slot preserving the MeshGraphNet interface.

    The class intentionally inherits the current MeshGraphNet behavior until a
    transformer implementation is added, so selecting it does not alter the
    existing training or rollout contract.
    """

    pass
