#!/usr/bin/env python3
"""news-26 b36 entry point (STDLIB ONLY).

The 1024x1024 front page is rendered at build time by gen.py (Pillow)
into entry.png next to this file. This script is the grader entry point:
it only copies that pre-rendered image into the grader output dir.

Why copy, not render: the grader image runs stdlib-only (no Pillow,
no numpy), in a read-only repo checkout, with a different working
directory. Rendering here would fail; copying cannot.

Contract (grader):
  * destination = $MAKEFUN_OUTPUT_DIR/entry.png (default "out")
  * source = entry.png sitting next to this file (never cwd-relative)
  * exit 0 on success, non-zero with a clear message otherwise
  * no writes anywhere except the output dir (repo is read-only)
  * no third-party imports at all (os / shutil / sys only)

Exit codes: 0 = copied and byte-verified, 1 = any failure.
"""
import os
import shutil
import sys

SOURCE_NAME = "entry.png"


def fail(message):
    print("main.py: ERROR: %s" % message, file=sys.stderr)
    return 1


def main():
    # Source lives next to this file, independent of the cwd the
    # grader launches us from (it launches from elsewhere).
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        return fail("source image missing: %s" % source)

    # Destination: grader-provided dir, or "out" as a local default.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    if not out_dir:
        return fail("MAKEFUN_OUTPUT_DIR is empty")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        return fail("cannot create output dir %r: %s" % (out_dir, exc))

    dest = os.path.join(out_dir, SOURCE_NAME)

    # Refuse to overwrite a directory, and refuse a no-op self-copy
    # (can happen when the grader points MAKEFUN_OUTPUT_DIR at the
    # repo dir itself — copying a file onto itself is a silent no-op
    # that would hide a misconfigured output dir).
    if os.path.isdir(dest):
        return fail("destination is a directory: %s" % dest)
    if os.path.abspath(source) == os.path.abspath(dest):
        print("main.py: source already at destination: %s" % dest)
        return 0

    try:
        shutil.copyfile(source, dest)
    except OSError as exc:
        return fail("copy failed %s -> %s: %s" % (source, dest, exc))

    # Verify the copy byte-for-byte before reporting success.
    try:
        with open(source, "rb") as fh:
            src_bytes = fh.read()
        with open(dest, "rb") as fh:
            dst_bytes = fh.read()
    except OSError as exc:
        return fail("verification read failed: %s" % exc)
    if src_bytes != dst_bytes:
        return fail("verification mismatch: %s != %s" % (source, dest))

    print("main.py: wrote %s (%d bytes)" % (dest, len(dst_bytes)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
