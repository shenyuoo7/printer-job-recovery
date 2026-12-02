import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class MediaTests(unittest.TestCase):
    def replay(self, events):
        gcode = b"G28\nG1 X5\nG1 X10\n"
        with tempfile.TemporaryDirectory() as directory:
            media = Path(directory) / "part.gcode"
            media.write_bytes(gcode)
            trace = Path(directory) / "trace.json"
            digest = hashlib.sha256(gcode).hexdigest()
            trace.write_text(json.dumps([
                {"event": event, "offset": offset, "sha256": digest if valid else "0" * 64}
                for event, offset, valid in events
            ]))
            return subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("media_resume_audit.py")),
                                   str(media), str(trace)], capture_output=True, text=True)

    def test_media_mismatch_cannot_release_checkpoint(self):
        result = self.replay([("read_error", 4, True), ("resume", 4, False), ("resume", 4, True),
                              ("dispatch", 4, True)])
        self.assertEqual(result.returncode, 1, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["decisions"], ["paused", "rejected", "resumed", "dispatched"])
        self.assertEqual(report["violations"][0]["reason"], "media_mismatch")

    def test_partial_line_and_dispatch_during_pause_are_rejected(self):
        result = self.replay([("read_error", 4, True), ("resume", 5, True),
                              ("dispatch", 4, True), ("cancel", 4, True)])
        self.assertEqual(result.returncode, 1, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual([row["reason"] for row in report["violations"]],
                         ["invalid_offset", "dispatch_while_paused"])
        self.assertEqual(report["state"], "cancelled")


if __name__ == "__main__":
    unittest.main()
