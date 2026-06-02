"""Compatibility wrapper for the historical evaluation entrypoint."""

from network1d.eval import *  # noqa: F401,F403
from network1d.eval import main


if __name__ == "__main__":
    main()
