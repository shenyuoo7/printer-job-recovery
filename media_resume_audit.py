"""Check the intended G-code checkpoint in an offline Buddy task trace."""
import argparse
import hashlib
import json
from pathlib import Path
import sys


def audit(gcode, events):
    if not isinstance(events, list) or not events or not gcode:
        raise ValueError("expected a nonempty G-code file and event array")
    current_hash = hashlib.sha256(gcode).hexdigest()
    state = "printing"
    checkpoint = None
    decisions, violations = [], []
    last_dispatch = None
    for index, row in enumerate(events, start=1):
        event, offset = row["event"], row["offset"]
        if event not in ("read_error", "pause", "resume", "dispatch", "cancel"):
            raise ValueError(f"unknown event at position {index}: {event}")
        reason = None
        if state == "cancelled":
            reason = "event_after_cancel"
        elif event == "cancel":
            state = "cancelled"
            decisions.append("cancelled")
        elif row["sha256"] != current_hash:
            reason = "media_mismatch"
        elif (type(offset) is not int or not 0 <= offset < len(gcode)
              or (offset and gcode[offset - 1] != 10)):
            reason = "invalid_offset"
        elif event in ("read_error", "pause"):
            if state != "printing" or (last_dispatch is not None and offset <= last_dispatch):
                reason = "invalid_checkpoint"
            else:
                state, checkpoint = "paused", offset
                decisions.append("paused")
        elif event == "resume":
            if state != "paused" or offset != checkpoint:
                reason = "checkpoint_mismatch"
            else:
                state = "printing"
                decisions.append("resumed")
        elif state == "paused":
            reason = "dispatch_while_paused"
        elif checkpoint is not None and offset != checkpoint:
            reason = "dispatch_skipped_checkpoint"
        elif last_dispatch is not None and offset <= last_dispatch:
            reason = "dispatch_repeated_offset"
        else:
            last_dispatch, checkpoint = offset, None
            decisions.append("dispatched")
        if reason:
            decisions.append("rejected")
            violations.append({"event_index": index, "reason": reason})
    return {"state": state, "decisions": decisions, "violations": violations}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("gcode", type=Path)
    parser.add_argument("events", type=Path)
    args = parser.parse_args()
    try:
        report = audit(args.gcode.read_bytes(), json.loads(args.events.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(error, file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return int(bool(report["violations"]))


if __name__ == "__main__":
    raise SystemExit(main())
