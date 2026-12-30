#!/usr/bin/env python3
"""
Parse link-check.json produced by find_broken_links.py and exit 1 if
definitively broken links are found.

Exit codes:
  0 — no broken links
  1 — broken links found (HTTP 404/410 on non-archive.org hosts)

HTTP codes that are treated as warnings (not failures):
  202 — browser check shown instead of the page
  401/403/429 — bot-blocking or auth-required
  500/502/503/504 — transient server errors

archive.org 404 responses are treated as warnings, not failures.
A 404 from archive.org means the specific snapshot was not captured,
not that the underlying content is gone.  Wayback Machine is also known
to block or throttle automated CI runners, making its 404 responses
unreliable as a quality signal.

Network-level errors (status_code=None, e.g. connection refused, timeout,
DNS failure) are also treated as warnings.  These indicate the URL could not
be verified from the CI environment — a common occurrence for archive.org
and other hosts that block automated runners — rather than that the link is
definitively broken.  A human-visible warning is still emitted.
"""
import json
import pprint
import sys

with open('link-check.json') as f:
    results = json.load(f)

# find_broken_links.py decides what counts as dead; see classify() there.
bad = [e for e in results if e['status'] == 'dead']
warn = [e for e in results if e['status'] == 'unverified']

if warn:
    print(
        'WARNING — URLs that may be bot-blocked, require auth, or have transient server errors'
        ' (not counted as failures):'
    )
    pprint.pprint(warn[:20])

if bad:
    print(f'{len(bad)} broken policy links detected:')
    pprint.pprint(bad)
    sys.exit(1)

print('No broken policy links found.')
