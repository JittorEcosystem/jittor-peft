# Upstream source

- Repository: https://github.com/huggingface/peft
- Version: v0.21.3
- Commit: `c77c81b9bfd0947e855a81303129a7202842877a`

No upstream snapshot is vendored in this repository: the official source, tests and
weights are fetched from upstream at the commit above. `upstream/lock.json` is the
machine-readable copy of that declaration; `support/upstream-suites.json` records the
runnable test selection (currently empty — no run has been registered). The source
check runs in `tools/upstream_inventory.py` and in the host contracts.
