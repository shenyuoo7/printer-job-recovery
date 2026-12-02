# Buddy G-code media checkpoint audit

This host audit checks a normalized log of print, pause, media-error, resume, dispatch and cancel decisions against the original plain-text G-code file. The log names the next byte offset and presenting file's SHA-256. The audit rejects a changed file, offset inside a line, or dispatch before a paused checkpoint is accepted. Once resumed, the first dispatch must match the checkpoint. An accepted cancellation closes the trace.

The model follows the role of `media_position()`, `media_prefetch` and the queue boundary in [src/common/marlin_server.cpp](https://github.com/prusa3d/Prusa-Firmware-Buddy/blob/b1043d68be188ad27ea72a14e160140e30e589f0/src/common/marlin_server.cpp). Its trace format and SHA-256 contract are supplied by this demo. The bundled events are synthetic. The audit has no integration with a printer, the native serial stream, binary G-code or motion planning.

## Replay

```text
python -B media_resume_audit.py demo.gcode demo.json
```

## Regression checks

```text
python -B -m unittest discover -s . -v
```

Requires Python 3.10 or newer and its standard library. Run from the repository root. Exit codes are 0 for accepted evidence, 1 for a reported issue, and 2 for invalid or incomplete input.
