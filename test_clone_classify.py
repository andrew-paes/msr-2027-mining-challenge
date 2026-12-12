"""Regression tests for checked Git queries and unchanged assignment semantics."""
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import clone_classify as cc
import rerun_classification as rerun
from rerun_classification import classify_reference


class CheckedGitTests(unittest.TestCase):
    def test_nonzero_is_not_an_empty_search(self):
        audit = []
        with patch.object(cc.subprocess, "run", return_value=subprocess.CompletedProcess([], 128, "", "fatal")):
            with self.assertRaises(cc.GitCommandError):
                cc.git("unused", "log", audit=audit)
        self.assertEqual(audit[0]["returncode"], 128)
        self.assertEqual(audit[0]["stderr"], "fatal")

    def test_successful_empty_query_is_valid(self):
        with patch.object(cc.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, "", "")):
            self.assertEqual(cc.git("unused", "log"), "")

    def test_timeout_and_os_error_are_recorded(self):
        for error, status in [(subprocess.TimeoutExpired(["git"], 1, output=b"partial"), "timeout"),
                              (OSError("missing executable"), "os_error")]:
            with self.subTest(status=status), patch.object(cc.subprocess, "run", side_effect=error):
                with self.assertRaises(cc.GitCommandError) as context:
                    cc.git("unused", "log")
                self.assertEqual(context.exception.record["status"], status)

    def test_failure_at_each_required_stage_has_no_category(self):
        row = dict(repo_name="example/repo", code_path="src/x.py",
                   artifact_path="openspec/changes/test/tasks.md", anchor_sha="anchor")
        ok = lambda text: subprocess.CompletedProcess([], 0, text, "")
        failure = subprocess.CompletedProcess([], 128, "", "fatal")
        # show, addition, follow, deletion, alternative-tree query
        successes = [ok("2026-01-02T00:00:00+00:00"),
                     ok("addition 2026-01-01T00:00:00+00:00"), ok(""), ok(""), ok("")]
        for index in range(5):
            with self.subTest(index=index), patch.object(cc.subprocess, "run", side_effect=successes[:index] + [failure]):
                result, commands = classify_reference(cc.Classifier("unused"), row)
                self.assertEqual(result["status"], "error")
                self.assertEqual(result["classification"], "")
                self.assertEqual(commands[-1]["returncode"], 128)

    def test_last_returned_addition_not_minimum_timestamp(self):
        clf = cc.Classifier("unused")
        with patch.object(clf, "_git", side_effect=[
            "2026-01-02T00:00:00+00:00",
            "older 2026-01-01T00:00:00+00:00\nlast 2026-01-03T00:00:00+00:00", ""]):
            self.assertEqual(clf.classify("src/x.py", "tasks.md", "anchor"), "created_later")

    def test_rename_precedes_empty_addition(self):
        clf = cc.Classifier("unused")
        with patch.object(clf, "_git", side_effect=["2026-01-02T00:00:00+00:00", "", "R100\told\tnew"]):
            self.assertEqual(clf.classify("src/x.py", "tasks.md", "anchor"), "renamed")

    def test_real_git_missing_path_and_invalid_anchor(self):
        with tempfile.TemporaryDirectory() as directory:
            def git(*args):
                return subprocess.run(["git", "-C", directory, *args], capture_output=True, text=True, check=True).stdout.strip()
            git("init", "--quiet")
            git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "--allow-empty", "-qm", "initial")
            anchor = git("rev-parse", "HEAD")
            clf = cc.Classifier(directory)
            self.assertEqual(clf.classify("missing.py", "tasks.md", anchor), "never")
            with self.assertRaises(cc.GitCommandError):
                clf.classify("missing.py", "tasks.md", "not-a-commit")
            self.assertTrue(any(r["returncode"] != 0 for r in clf.commands))

    def test_path_resolution_unchanged(self):
        self.assertEqual(cc.resolve_code_path("../x.py", "openspec/changes/task/tasks.md"), "openspec/changes/x.py")

    def test_legacy_cli_refuses_historical_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "existing.csv"
            output.write_text("preserved", encoding="utf-8")
            with patch("sys.argv", ["clone_classify.py", "--output", str(output)]):
                with self.assertRaises(SystemExit) as context:
                    cc.main()
            self.assertEqual(context.exception.code, 2)
            self.assertEqual(output.read_text(encoding="utf-8"), "preserved")

    def test_rerun_refuses_existing_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch("sys.argv", ["rerun_classification.py", "--output-dir", directory]):
                with self.assertRaises(FileExistsError):
                    rerun.main()


if __name__ == "__main__":
    unittest.main()