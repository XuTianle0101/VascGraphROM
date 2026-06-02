class PhysicsProjector:
    """Optional no-op projection hook for physics-aware experiments."""

    def __init__(self, enabled=False):
        self.enabled = enabled

    def project(self, graph, features, params=None):
        return features
