"""Check standalone contents and execute all three validators on synthetic records."""
import copy
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT / "skills/harmonizer/scripts/check_review.py"
ABSTRACTION = ROOT / "skills/harmonizer/scripts/check_abstraction.py"
MAP = ROOT / "skills/knowledge-mapper/scripts/check_map.py"


def invoke(script, *documents):
    with tempfile.TemporaryDirectory() as folder:
        paths = []
        for index, document in enumerate(documents):
            path = Path(folder) / f"fixture-{index}.json"
            path.write_text(json.dumps(document), encoding="utf-8")
            paths.append(path)
        result = subprocess.run(
            [sys.executable, "-I", "-B", str(script), *(str(path) for path in paths)],
            capture_output=True, timeout=10, text=True, check=False,
        )
    return result.returncode, json.loads(result.stdout)


class CollectionTests(unittest.TestCase):
    def test_source_inventory_and_digests(self):
        manifest = json.loads((ROOT / "SOURCES.json").read_text(encoding="utf-8"))["files"]
        files = {path.relative_to(ROOT).as_posix(): path for path in (ROOT / "skills").rglob("*") if path.is_file()}
        self.assertEqual(set(files), set(manifest))
        self.assertEqual(sum(p.name == "SKILL.md" for p in files.values()), 12)
        for name, path in files.items():
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), manifest[name]["sha256"], name)

    def test_local_links(self):
        for doc in [ROOT / "README.md", *(ROOT / "skills").rglob("*.md")]:
            for destination in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
                if destination.startswith(("https://", "#")):
                    continue
                path = (doc.parent / destination.split("#", 1)[0]).resolve()
                self.assertTrue(path.is_relative_to(ROOT) and path.is_file(), f"{doc.name}: {destination}")

    def test_review_gate(self):
        contract = {"revision": "demo1", "criteria": [{"id": "count"}]}
        record = {"revision": "demo1", "reviewer": "reader", "reviewer_started_by": "owner",
                  "contributors": ["writer"], "saw_other_verdicts": False,
                  "criteria": [{"id": "count", "met": True, "evidence": "Recounted all six example items."}]}
        code, result = invoke(REVIEW, contract, record)
        self.assertEqual((code, result["disposition"]), (0, "READY FOR THE HUMAN"))
        for change in ({"reviewer": "writer"}, {"revision": "other"}, {"saw_other_verdicts": True}):
            code, result = invoke(REVIEW, contract, {**record, **change})
            self.assertNotEqual(code, 0)
            self.assertNotEqual(result["disposition"], "READY FOR THE HUMAN")

    def test_knowledge_confirmations(self):
        node = {"id": "topic", "label": "Sample topic", "tier": "strong", "source": "self_reported"}
        graph = {"schema_version": "knowledge_mapper.graph.v1", "updated_date": "2026-01-01",
                 "nodes": [node], "edges": [], "taken_on_trust": [],
                 "communication_profile": {"explanation_style": [], "avoid": []}}
        draft = {"user_said": "I know the sample topic", "quotes": {"node:topic": "I know the sample topic"}, "graph": graph}
        confirmation = {"confirmed": {"node:topic": copy.deepcopy(node)}}
        code, result = invoke(MAP, draft)
        self.assertEqual((code, result["accepted_graph"]["nodes"]), (3, []))
        code, result = invoke(MAP, draft, confirmation)
        self.assertEqual((code, result["accepted_graph"]["nodes"]), (0, [node]))
        node["tier"] = "expert"
        code, result = invoke(MAP, draft, confirmation)
        self.assertEqual((code, result["accepted_graph"]["nodes"]), (3, []))

    def test_abstraction_seal_and_score(self):
        trial = {
            "relation": "Portable export means a second operator can restore and verify history offline.",
            "near_miss": "A UI download button tied to the original host.",
            "intent": {"question": "Does the second reading match your intent?", "predict": "yes"},
            "transfer": {"question": "Can a second operator restore it offline?", "predict": "yes"},
            "explanation": {
                "expected": "Names offline operator independence as the boundary.",
                "miss": "Treats any file download as sufficient.",
            },
        }
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "trial.json"
            path.write_text(json.dumps(trial), encoding="utf-8")

            def run_cli(*cli_args):
                return subprocess.run(
                    [sys.executable, "-I", "-B", str(ABSTRACTION), *cli_args],
                    capture_output=True, timeout=10, text=True, check=False,
                )

            sealed = run_cli("seal", str(path))
            self.assertEqual(sealed.returncode, 0, sealed.stderr)
            digest = sealed.stdout.strip()
            self.assertEqual(digest, hashlib.sha256(path.read_bytes()).hexdigest())

            # Clean score with explanation rubric + evidence
            scored = run_cli(
                "score", str(path), digest,
                "--intent", "yes", "--transfer", "no",
                "--explanation", "hit", "--evidence", "Cited independent offline restore.",
            )
            self.assertEqual(scored.returncode, 0, scored.stderr)
            self.assertEqual(
                json.loads(scored.stdout),
                {
                    "intent": "hit",
                    "transfer": "miss",
                    "explanation": "hit",
                    "evidence": "Cited independent offline restore.",
                },
            )

            # Reject missing evidence, unsealed partial rating, and tampered file bytes
            bad_ev = run_cli("score", str(path), digest, "--explanation", "hit", "--evidence", "   ")
            self.assertNotEqual(bad_ev.returncode, 0)
            bad_partial = run_cli(
                "score", str(path), digest, "--explanation", "partial", "--evidence", "halfway"
            )
            self.assertNotEqual(bad_partial.returncode, 0)
            path.write_text(json.dumps({**trial, "near_miss": "Edited after seal"}), encoding="utf-8")
            tampered = run_cli("score", str(path), digest, "--intent", "yes")
            self.assertNotEqual(tampered.returncode, 0)
