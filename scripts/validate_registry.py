#!/usr/bin/env python3
"""Validate taxonomy IDs and policy/idea relationships.

Kept under its historical name because CI and contributor docs reference it.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_knowledge import load_taxonomy, load_policies, load_ideas  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def main():
    taxonomy = load_taxonomy(ROOT / 'data' / 'taxonomy.yaml')
    policies, policy_errors = load_policies(taxonomy, ROOT / '_policies', strict=False)
    _, idea_errors = load_ideas(set(policies), taxonomy, ROOT / '_ideas', strict=False)
    errors = policy_errors + idea_errors
    if errors:
        print('Validation errors:')
        for error in errors:
            print('-', error)
        raise SystemExit(2)
    print(f"Registry validation passed ({len(policies)} policies)")


if __name__ == '__main__':
    main()
