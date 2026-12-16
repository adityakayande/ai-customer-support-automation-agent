import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_PATH = ROOT / "workflows" / "n8n" / "customer_support_triage_openrouter.json"


class WorkflowExportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workflow = json.loads(WORKFLOW_PATH.read_text(encoding="utf-8"))
        cls.nodes = {node["name"]: node for node in cls.workflow["nodes"]}

    def test_required_nodes_exist(self):
        expected = {
            "Support Intake", "Normalize & Validate", "OpenRouter - Triage & Draft",
            "Parse & Apply Safety Rules", "Urgent Escalation?", "Human Review Required?",
            "Respond - Urgent Escalation", "Respond - Human Review", "Respond - Draft Ready",
        }
        self.assertTrue(expected.issubset(self.nodes))

    def test_openrouter_endpoint_and_model(self):
        node = self.nodes["OpenRouter - Triage & Draft"]
        self.assertEqual(node["parameters"]["url"], "https://openrouter.ai/api/v1/chat/completions")
        self.assertIn("google/gemini-2.5-flash-lite", node["parameters"]["jsonBody"])

    def test_no_api_key_in_export(self):
        serialized = json.dumps(self.workflow)
        self.assertNotIn("sk-or-v1-", serialized)
        self.assertEqual(self.nodes["OpenRouter - Triage & Draft"]["parameters"]["genericAuthType"], "httpHeaderAuth")

    def test_fail_closed_safety_flags(self):
        code = self.nodes["Parse & Apply Safety Rules"]["parameters"]["jsCode"]
        self.assertIn("send_to_customer:false", code)
        self.assertIn("auto_send_enabled:false", code)
        self.assertIn("urgent_escalation", code)
        self.assertIn("quality_and_safety", code)

    def test_sample_tickets_are_valid_json(self):
        for path in (ROOT / "examples" / "tickets").glob("*.json"):
            with self.subTest(path=path.name):
                payload = json.loads(path.read_text(encoding="utf-8"))
                self.assertTrue(payload.get("message"))


if __name__ == "__main__":
    unittest.main()
