#!/usr/bin/env python3
"""Backward-compatible entry point for the knowledge-layer build."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_knowledge import build  # noqa: E402

if __name__ == '__main__':
    build()
