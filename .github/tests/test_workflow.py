"""Run with python .github/tests/test_workflow.py in the patch checkout."""
import unittest
from pathlib import Path


class PublicationWorkflow(unittest.TestCase):
    def test_validation_cannot_displace_a_queued_push(self):
        workflow = (Path(__file__).parents[1] / "workflows/publish-patch.yml").read_text()
        settings, jobs = workflow.split("\njobs:\n")
        validate, writers = jobs.split("\n  publish:\n")
        publish, release = writers.split("\n  release-updater:\n")
        self.assertNotIn("concurrency:", settings + validate)
        self.assertIn("contents: read", settings)
        self.assertNotIn("contents: write", validate)
        self.assertIn("inputs.operation == 'Validate patch'", validate)
        self.assertIn("publish_patch.py --dry-run", validate)
        self.assertIn("github.event_name != 'workflow_dispatch' || inputs.operation == 'Publish patch'", publish)
        self.assertIn("concurrency: dxvk-patch-feed", publish)
        self.assertIn("concurrency: dxvk-updater-release", release)


if __name__ == "__main__":
    unittest.main()
