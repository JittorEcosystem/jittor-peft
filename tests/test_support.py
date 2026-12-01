"""The task map, the scope model and the upstream snapshot have to agree."""

import copy
import hashlib
import json
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import support_matrix  # noqa: E402


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class TestSupport(unittest.TestCase):
    def test_every_task_is_an_upstream_example(self):
        tasks = load("support/tasks.json")
        lock = load("upstream/lock.json")
        self.assertEqual(set(tasks), set(lock["examples"]))
        for path, title in tasks.items():
            self.assertIn(lock["examples"][path], ("dir", "file"), path)
            self.assertTrue(title["zh"] and title["en"], path)

    def test_every_case_matches_a_task(self):
        scope = load("support/scope.json")
        tasks = load("support/tasks.json")
        keys = {case.get("example") for case in scope["cases"]}
        self.assertEqual(keys, set(tasks))

    def test_every_case_declares_every_backend(self):
        scope = load("support/scope.json")
        allowed = {"unverified", "bounded_pass", "partial", "blocked", "not_applicable"}
        for case in scope["cases"]:
            self.assertEqual(set(case["backends"]), {"cpu", "cuda", "rocm", "ascend"}, case["id"])
            for device, claim in case["backends"].items():
                self.assertIn(claim["status"], allowed, (case["id"], device))

    def test_upstream_snapshot_matches_the_lock(self):
        lock = load("upstream/lock.json")
        root = ROOT / lock.get("snapshot_root", "upstream/snapshot")
        self.assertTrue(lock["files"], "the snapshot records no files")
        for rel, expected in lock["files"].items():
            path = root / rel
            self.assertTrue(path.is_file(), rel)
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), expected, rel)
        licence = lock.get("license") or {}
        if licence:
            path = root / licence["path"]
            self.assertTrue(path.is_file(), licence["path"])

    def test_official_suites_name_snapshot_files(self):
        lock = load("upstream/lock.json")
        root = ROOT / lock.get("snapshot_root", "upstream/snapshot")
        suites = load("support/upstream-suites.json")["suites"]
        self.assertTrue(suites, "no official suite is selected")
        for name, paths in suites.items():
            self.assertTrue(paths, name)
            for rel in paths:
                # A suite may select node ids (`file::Class::test`); the
                # snapshot check applies to the file part.
                self.assertTrue((root / rel.split("::", 1)[0]).is_file(), (name, rel))

    def test_lock_matches_the_compatibility_pin(self):
        lock = load("upstream/lock.json")
        compat = load("compatibility.json")
        self.assertEqual(lock["commit"], compat["upstream"]["commit"])
        self.assertEqual(lock["version"], compat["upstream"]["version"])


class TestProvenanceGate(unittest.TestCase):
    def test_current_matrix_passes_jittor_provenance_gate(self):
        scope, tasks, results, lock, compat, suites = support_matrix.load()
        support_matrix.check(scope, tasks, results, lock, compat, suites)

    def test_check_rejects_native_pytorch_cuda_example(self):
        scope, tasks, results, lock, compat, suites = support_matrix.load()
        cuda_run_id = next(
            k for k, v in results["example_runs"].items() if v.get("device") == "cuda"
        )
        for mutation in (
            {"torch_namespace_owned": False},
            {"native_torch_modules": ["torch._C"]},
            {"backend_fallback_attempts": 1},
            {"versions": {"torch": "2.15.0+cu132"}},
        ):
            mutated = copy.deepcopy(results)
            mutated["example_runs"][cuda_run_id].update(mutation)
            with self.assertRaises(ValueError):
                support_matrix.check(scope, tasks, mutated, lock, compat, suites)

    def test_record_example_rejects_missing_or_native_torch_ownership(self):
        scope, _, results, lock, compat, _ = support_matrix.load()
        case = next(c for c in scope["cases"] if c["backends"]["cuda"]["status"] == "blocked")
        case["backends"]["cuda"] = {"status": "unverified"}
        base = {
            "kind": "example",
            "backend": "jittor",
            "device": "cuda",
            "hardware": "NVIDIA GeForce RTX 4090",
            "upstream_commit": lock["commit"],
            "upstream_path": case["example"],
            "framework_commit": compat["framework_source"]["commit"],
            "exit_code": 0,
            "backend_fallback_attempts": 0,
        }
        for bad_patch in (
            {},
            {"torch_namespace_owned": False},
            {"torch_namespace_owned": True, "native_torch_modules": ["torch._C"]},
            {"torch_namespace_owned": True, "backend_fallback_attempts": 2},
        ):
            payload = dict(base, **bad_patch)
            with tempfile.TemporaryDirectory() as tmp:
                p = pathlib.Path(tmp) / "ev.json"
                p.write_text(json.dumps(payload), encoding="utf-8")
                with self.assertRaises(ValueError):
                    support_matrix.record_example(
                        p, case["id"], "cuda", "NVIDIA GeForce RTX 4090",
                        copy.deepcopy(scope), copy.deepcopy(results), lock, compat,
                    )

    def test_record_suite_rejects_native_pytorch_evidence(self):
        _, _, results, lock, _, _ = support_matrix.load()
        payload = {
            "backend": "jittor",
            "device": "cuda",
            "hardware": "NVIDIA GeForce RTX 4090",
            "upstream_commit": lock["commit"],
            "suite": "smoke",
            "nodes": ["tests/test_config.py::TestPeftConfig::test_from_peft_type"],
            "torch_namespace_owned": False,
            "native_torch_modules": ["torch._C"],
        }
        with tempfile.TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "suite.json"
            p.write_text(json.dumps(payload), encoding="utf-8")
            with self.assertRaises(ValueError):
                support_matrix.record_suite(p, "cuda", "NVIDIA GeForce RTX 4090", copy.deepcopy(results), lock)


if __name__ == "__main__":
    unittest.main()
