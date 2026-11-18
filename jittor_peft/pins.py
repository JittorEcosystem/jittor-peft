"""What this integration is pinned against."""

import json
import pathlib

PACKAGE = "jittor-peft"
MODULE = "jittor_peft"
VERSION = "2.0.0.dev1"

FRAMEWORK_REPOSITORY = "https://github.com/Jittor/jittor"
FRAMEWORK_COMMIT = "0a23c2410cf3571e15200466b4caf4019f90d8cf"
FRAMEWORK_VERSION = "2.0.2"
REQUIRED_FRAMEWORK_CAPABILITY = "backend_compute_stream_acquire"

UPSTREAM_PACKAGE = "peft"
UPSTREAM_REPOSITORY = "https://github.com/huggingface/peft"
UPSTREAM_VERSION = "v0.21.3"
UPSTREAM_COMMIT = "c77c81b9bfd0947e855a81303129a7202842877a"


def compatibility():
    path = pathlib.Path(__file__).resolve().parents[1] / "compatibility.json"
    return json.loads(path.read_text(encoding="utf-8"))


def describe_versions():
    return {
        "framework": FRAMEWORK_VERSION,
        "framework_commit": FRAMEWORK_COMMIT,
        "upstream": UPSTREAM_VERSION,
        "upstream_commit": UPSTREAM_COMMIT,
    }
