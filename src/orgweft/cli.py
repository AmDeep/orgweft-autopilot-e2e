"""Command-line entry point for the disposable package."""

from __future__ import annotations

import argparse


def main() -> int:
    """Print command usage and exit successfully."""
    parser = argparse.ArgumentParser(
        prog="orgweft",
        description="Disposable automation-test package.",
    )
    parser.parse_args()
    return 0
