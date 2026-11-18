# Upstream guide

Upstream: https://github.com/huggingface/peft @ `c77c81b9bfd0947e855a81303129a7202842877a` (v0.21.3).

- The official tests live in the upstream checkout (`tests/` or `test/`); run them the
  upstream way;
- No upstream snapshot is vendored here: `upstream/lock.json` fixes the source and
  `support/upstream-suites.json` records runnable selections; see `upstream/README.md`
  for why;
- Failures are recorded as upstream defects here, never worked around.
