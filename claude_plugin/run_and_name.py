"""`plugin_runner.py run --name-speakers`: a transcription, then the naming window.

The skill asks every question up front, so nothing has to happen after the
run. When the user chose to name the speakers, `run` opens the naming window
itself as soon as a labelled transcription succeeds, and reports how that went
under the top-level `"naming"` key of the run report. Without the flag, after
a failed run, or when the transcript has no speaker labels, `"naming"` is null.

The run's exit code is always the transcription's: a window that does not open
never turns a finished transcript into a failure. The naming report holds no
transcript text (see claude_plugin/naming_window.py), so the run report keeps
the privacy rule of claude_plugin/transcription_run.py.
"""

import os

from claude_plugin.naming_window import open_naming_window
from claude_plugin.transcription_run import run_transcription

NAMING_KEY = "naming"
# Reported if opening the window fails in a way naming_window did not foresee.
UNEXPECTED_NAMING_FAILURE = "naming_failed"


def run_and_maybe_name(data_dir, python, transcribe_flags, name_speakers, repo_folder, host):
    """Run the transcription, then open the naming window when asked. Returns (report, exit_code)."""
    report, exit_code = run_transcription(data_dir, python, transcribe_flags, repo_folder, host)
    naming = None
    if name_speakers and has_speaker_labels(report):
        transcript = os.path.join(repo_folder, report["result"]["output"])  # cwd of the child
        naming = naming_report(data_dir, python, transcript, repo_folder, host)
    report[NAMING_KEY] = naming
    return report, exit_code


def has_speaker_labels(report):
    """True for a successful run whose result counted at least one speaker."""
    if not report.get("ok"):
        return False
    speakers = (report.get("result") or {}).get("speakers")
    return isinstance(speakers, int) and not isinstance(speakers, bool) and speakers > 0


def naming_report(data_dir, python, transcript, repo_folder, host):
    """open_naming_window's report. Any surprise becomes `opened` false, never a raise."""
    try:
        report, _ = open_naming_window(data_dir, python, transcript, repo_folder, host)
    except Exception:  # the transcript is done; nothing here may hide that
        return {"ok": False, "opened": False, "method": None,
                "reason": UNEXPECTED_NAMING_FAILURE, "manual_command": None}
    return report
