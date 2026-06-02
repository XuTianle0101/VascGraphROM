"""Compatibility wrapper for the historical training entrypoint."""

from network1d.train import *  # noqa: F401,F403
from network1d.train import main


if __name__ == "__main__":
    main()
