"""Rollout evaluation entrypoint.

This module keeps rollout-focused commands separate from training while
reusing the existing evaluation implementation.
"""

from network1d.eval import *  # noqa: F401,F403
from network1d.eval import main


if __name__ == "__main__":
    main()
