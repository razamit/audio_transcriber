"""plugin_runner.py run --name-speakers: the naming window opens from the run itself.

No model runs and no window opens. One fake process launcher plays both the
transcribe.py child and macOS's `open`; the transcript it "wrote" is a real
file in a scratch folder, so the naming checks run for real.
"""

import json
import os
import shlex
import unittest
from unittest import mock

from claude_plugin import run_and_name
from tests.test_naming_window import SECRET_LINE, NamingWindowTestCase
from tests.test_plugin_runner import SEGMENT_TEXT

OPEN_PROGRAM = "/usr/bin/open"


class RunAndNameTestCase(NamingWindowTestCase):
    def setUp(self):
        super().setUp()
        self.processes.respond = self.respond
        self.child = (0, self.result_line(speakers=2), SEGMENT_TEXT + "\n")
        self.open_exit_code = 0

    def result_line(self, speakers):
        return json.dumps({"output": self.transcript, "language": "he",
                           "speakers": speakers, "elapsed_s": 12.5}) + "\n"

    def respond(self, command):
        """transcribe.py gives `self.child`; `open` records the script it was handed."""
        if command[0] == OPEN_PROGRAM:
            self.record_command_file(command)
            return self.open_exit_code, "", ""
        return self.child

    def run_command(self, *runner_flags, separator=True, **host_options):
        argv = ["run", "--data-dir", self.data_dir, *runner_flags]
        argv += (["--"] if separator else []) + ["--file", "/a/call.m4a", "--lang", "he"]
        code, report, output = self.run_main(argv, host=self.host(**host_options))
        self.assertTrue(output.isascii(), "the JSON must be ASCII")
        self.assertNotIn(SECRET_LINE, output)
        self.assertNotIn("secret merger", output)
        return code, report

    def programs_started(self):
        return [command[0] for command, _ in self.processes.calls]


class NamingAfterTheRunTests(RunAndNameTestCase):
    def test_flag_and_speakers_open_the_window_and_nest_its_report(self):
        code, report = self.run_command("--name-speakers")
        self.assertEqual((code, report["ok"], report["exit_code"]), (0, True, 0))
        self.assertEqual(report["result"]["speakers"], 2)
        naming = report["naming"]
        self.assertEqual((naming["ok"], naming["opened"], naming["method"], naming["reason"]),
                         (True, True, "macos_terminal_command_file", None))
        self.assertEqual(self.programs_started(), [self.python, OPEN_PROGRAM])
        exec_line = self.command_file_text.splitlines()[-1]
        self.assertEqual(shlex.split(exec_line)[-1], self.transcript)
        self.assertEqual(shlex.split(naming["manual_command"])[-1], self.transcript)

    def test_transcribe_flags_pass_through_untouched(self):
        self.run_command("--name-speakers")
        command, _ = self.processes.calls[0]
        self.assertEqual(command[3:], ["--file", "/a/call.m4a", "--lang", "he", "--json"])

    def test_flag_works_without_the_separator(self):
        code, report = self.run_command("--name-speakers", separator=False)
        self.assertEqual((code, report["naming"]["opened"]), (0, True))
        command, _ = self.processes.calls[0]
        self.assertNotIn("--name-speakers", command)

    def test_flag_after_the_transcribe_flags_without_a_separator(self):
        argv = ["run", "--data-dir", self.data_dir, "--file", "/a/call.m4a", "--lang", "he",
                "--name-speakers"]
        code, report, _ = self.run_main(argv, host=self.host())
        self.assertEqual((code, report["naming"]["opened"]), (0, True))
        command, _ = self.processes.calls[0]
        self.assertEqual(command[3:], ["--file", "/a/call.m4a", "--lang", "he", "--json"])


class NoWindowTests(RunAndNameTestCase):
    def test_no_speaker_labels_gives_naming_null(self):
        for speakers in (None, 0):
            with self.subTest(speakers=speakers):
                self.processes.calls.clear()
                self.child = (0, self.result_line(speakers), "")
                code, report = self.run_command("--name-speakers")
                self.assertEqual((code, report["ok"], report["naming"]), (0, True, None))
                self.assertEqual(self.programs_started(), [self.python])

    def test_without_the_flag_naming_is_null(self):
        code, report = self.run_command()
        self.assertEqual((code, report["ok"], report["naming"]), (0, True, None))
        self.assertEqual(self.programs_started(), [self.python])

    def test_a_failed_run_never_opens_a_window(self):
        for exit_code, stderr in ((1, SEGMENT_TEXT + "\nFailed:\nRuntimeError: boom\n"),
                                  (2, "Not a file: /a/call.m4a\n")):
            with self.subTest(exit_code=exit_code):
                self.processes.calls.clear()
                self.child = (exit_code, "", stderr)
                code, report = self.run_command("--name-speakers")
                self.assertEqual((code, report["ok"], report["naming"]), (exit_code, False, None))
                self.assertEqual(self.programs_started(), [self.python])

    def test_exit_0_without_a_result_line_opens_nothing(self):
        self.child = (0, "", SEGMENT_TEXT + "\n")
        code, report = self.run_command("--name-speakers")
        self.assertEqual((code, report["ok"], report["naming"]), (1, False, None))
        self.assertEqual(self.programs_started(), [self.python])

    def test_other_commands_refuse_the_flag(self):
        for command in ("status", "install"):
            with self.subTest(command=command):
                code, report, _ = self.run_main([command, "--data-dir", self.data_dir,
                                                 "--name-speakers"], host=self.host())
                self.assertEqual((code, report["error"]), (2, "usage"))


class WindowFailureKeepsTheRunTests(RunAndNameTestCase):
    def assert_run_kept(self, code, report, reason):
        self.assertEqual((code, report["ok"], report["exit_code"]), (0, True, 0))
        self.assertEqual(report["result"]["output"], self.transcript)
        naming = report["naming"]
        self.assertEqual((naming["ok"], naming["opened"], naming["reason"]), (False, False, reason))

    def test_open_that_fails_keeps_ok_and_exit_0(self):
        self.open_exit_code = 1
        code, report = self.run_command("--name-speakers")
        self.assert_run_kept(code, report, "launch_failed")
        self.assertIn("name_speakers.py", report["naming"]["manual_command"])

    def test_remote_session_reports_the_fallback(self):
        code, report = self.run_command("--name-speakers",
                                        environ={"SSH_CONNECTION": "1.2.3.4 5 6.7.8.9 22"})
        self.assert_run_kept(code, report, "remote_session")
        self.assertEqual(self.programs_started(), [self.python])

    def test_transcript_without_the_header_reports_the_fallback(self):
        self.write_file(self.transcript, f"[00:00:01] {SECRET_LINE}\n")
        code, report = self.run_command("--name-speakers")
        self.assert_run_kept(code, report, "not_a_speaker_transcript")

    def test_an_unexpected_error_in_naming_keeps_the_run(self):
        with mock.patch.object(run_and_name, "open_naming_window",
                               side_effect=RuntimeError(SECRET_LINE)):
            code, report = self.run_command("--name-speakers")
        self.assert_run_kept(code, report, run_and_name.UNEXPECTED_NAMING_FAILURE)
        self.assertIsNone(report["naming"]["manual_command"])


class SpeakerLabelCheckTests(RunAndNameTestCase):
    def test_only_a_positive_whole_count_on_success_counts(self):
        cases = (({"ok": True, "result": {"speakers": 3}}, True),
                 ({"ok": True, "result": {"speakers": 0}}, False),
                 ({"ok": True, "result": {"speakers": None}}, False),
                 ({"ok": True, "result": {"speakers": True}}, False),
                 ({"ok": True, "result": {"speakers": "2"}}, False),
                 ({"ok": False, "result": None}, False))
        for report, expected in cases:
            with self.subTest(report=report):
                self.assertIs(run_and_name.has_speaker_labels(report), expected)


if __name__ == "__main__":
    unittest.main()
