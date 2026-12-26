"""Offline regression checks for the public refresh publication gates."""
from pathlib import Path
import re
import subprocess
import unittest


WORKFLOW = Path(__file__).resolve().parents[1] / ".github/workflows/render-public-index.yml"
OBSERVERS = {
    "imports": "tools/sync_external_status.py",
    "observations": "tools/check_repository_freshness.py",
    "activity": "tools/observe_activity.py",
}
RENDER = "Render coordination pages from retained observations"
VALIDATE = "Validate freshness logic and generated pages"
FINAL = "Report failed public observations"


def workflow_steps():
    # Read only the flat steps and literal run blocks used by this workflow.
    steps = []
    for match in re.finditer(r"^      - name: ([^\n]+)\n(.*?)(?=^      - name: |\Z)",
                             WORKFLOW.read_text(), re.MULTILINE | re.DOTALL):
        name, body = match.groups()
        step = {"name": name}
        for field in ("id", "if", "continue-on-error"):
            value = re.search(rf"^        {field}: (.+)$", body, re.MULTILINE)
            if value:
                step[field] = value[1]
        run = re.search(r"^        run: (.+)$", body, re.MULTILINE)
        if run:
            step["run"] = ("\n".join(line[10:] for line in body[run.end():].splitlines()
                                     if line.startswith("          ")) if run[1] == "|" else run[1])
        steps.append(step)
    return steps


class RefreshWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.steps = workflow_steps()
        self.named = {step["name"]: step for step in self.steps}

    def test_collection_is_recoverable_but_render_and_validation_are_required(self):
        observers = {step.get("id"): step for step in self.steps if step.get("id") in OBSERVERS}
        self.assertEqual(set(observers), set(OBSERVERS))
        for key, script in OBSERVERS.items():
            self.assertEqual(observers[key]["run"], f"python3 {script}")
            self.assertEqual(observers[key].get("continue-on-error"), "true")
            self.assertNotIn("if", observers[key])
            self.assertLess(self.steps.index(observers[key]), self.steps.index(self.named[RENDER]))
        self.assertEqual(self.named[RENDER]["run"], "python3 tools/refresh_public_coordination.py")
        self.assertIn("python3 tools/refresh_public_coordination.py --check", self.named[VALIDATE]["run"])
        self.assertIn("python3 tools/test_refresh_workflow.py", self.named[VALIDATE]["run"])
        for name in (RENDER, "Check maintained person registry and summary freshness", VALIDATE,
                     "Test content inventory contract", "Commit regenerated index",
                     "Refresh content inventory after committed observations", "Publish refreshed pages"):
            self.assertNotIn("if", self.named[name], name)
            self.assertNotIn("continue-on-error", self.named[name], name)
        order = [self.steps.index(self.named[name]) for name in
                 (RENDER, VALIDATE, "Commit regenerated index", "Publish refreshed pages", FINAL)]
        self.assertEqual(order, sorted(order))
        expected = "always() && (" + " || ".join(
            f"steps.{key}.outcome == 'failure'" for key in OBSERVERS) + ")"
        self.assertEqual(self.named[FINAL]["if"], expected)
        self.assertEqual(self.named[FINAL]["run"], "exit 1")

    def simulate(self, failing_command=None, observation_failure=False):
        # Execute the actual run blocks with commands stubbed, never Git/network/source tools.
        stubs = r'''
python3() {
    printf 'python3 %s\n' "$*"
    [[ "$FAIL_OBSERVATION" != true || "$*" != tools/check_repository_freshness.py ]] &&
        [[ "python3 $*" != "$FAIL_COMMAND" ]]
}
node() { printf 'node %s\n' "$*"; [[ "node $*" != "$FAIL_COMMAND" ]]; }
gh() { printf 'gh %s\n' "$*"; }
git() { printf 'git %s\n' "$*"; [[ "$1" != diff ]]; }
'''
        failed, observation_failed, published, executed = False, False, False, []
        first = next(index for index, step in enumerate(self.steps) if step.get("id") == "imports")
        for step in self.steps[first:]:
            if "run" not in step:
                continue
            if step["name"] == FINAL:
                if not observation_failed:
                    continue
            elif failed:
                continue
            executed.append(step["name"])
            result = subprocess.run(
                ["/bin/bash", "-e", "-o", "pipefail", "-c", stubs + "\n" + step["run"]],
                env={"FAIL_COMMAND": failing_command or "",
                     "FAIL_OBSERVATION": "true" if observation_failure else "false"},
                capture_output=True, text=True,
            )
            if result.returncode:
                if step.get("continue-on-error") == "true":
                    observation_failed = True
                else:
                    failed = True
            if step["name"] == "Publish refreshed pages" and result.returncode == 0:
                published = True
        return failed, published, executed

    def test_success_publishes(self):
        failed, published, _ = self.simulate()
        self.assertFalse(failed)
        self.assertTrue(published)

    def test_collection_failures_publish_valid_evidence_but_fail_final_outcome(self):
        for script in OBSERVERS.values():
            with self.subTest(script=script):
                failed, published, executed = self.simulate(f"python3 {script}")
                self.assertTrue(failed)
                self.assertTrue(published)
                self.assertIn(RENDER, executed)
                self.assertIn(VALIDATE, executed)
                self.assertIn(FINAL, executed)

    def test_render_and_validation_failures_never_commit_or_publish(self):
        for command in ("python3 tools/refresh_public_coordination.py",
                        "python3 tools/render_person_content.py --check",
                        "python3 tools/test_activity.py",
                        "python3 tools/refresh_public_coordination.py --check",
                        "python3 tools/triage_content_requests.py check --schema"):
            for observation_failure in (False, True):
                with self.subTest(command=command, observation_failure=observation_failure):
                    failed, published, executed = self.simulate(command, observation_failure)
                    self.assertTrue(failed)
                    self.assertFalse(published)
                    self.assertNotIn("Commit regenerated index", executed)


if __name__ == "__main__":
    unittest.main()
