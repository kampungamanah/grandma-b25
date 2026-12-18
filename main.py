#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — make.fun entry.

Writes one grandma text (at most 120 characters) to /output/entry.txt,
then verifies the written file against the competition gate:
UTF-8 text, 1 to 120 characters, not only white space, a single line.

The line: Grandma joins her grandchild's dating app, gets matched with
Grandpa, and swipes left on her own husband of 58 years over a $20 debt.
Concrete scene, named details (Grandpa, 58 years, $20), final twist —
in Grandma's own texting voice ("dear", "Love, Grandma").
"""

import os
import sys

LINE = (
    "I joined your dating app, dear. It matched me with Grandpa. "
    "Swiped left. 58 years and he owes me $20. Love, Grandma"
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")

MIN_CHARS = 1
MAX_CHARS = 120


def check_line(line):
    """Return a list of (name, passed, detail) gate checks for one line."""
    checks = []

    count = len(line)
    checks.append((
        "length 1-120 characters",
        MIN_CHARS <= count <= MAX_CHARS,
        f"{count} characters",
    ))

    checks.append((
        "not only white space",
        bool(line.strip()),
        "has visible text" if line.strip() else "empty or blank",
    ))

    single = "\n" not in line and "\r" not in line
    checks.append((
        "single line",
        single,
        "no line breaks" if single else "contains a line break",
    ))

    # Stricter form guard: the gate expects one clean text line. Reject
    # anything that reads as a second message, a pasted link, or
    # machine-formatted text rather than a grandma text.
    lowered = line.lower()
    has_link = (
        "http://" in lowered
        or "https://" in lowered
        or "www." in lowered
        or "://" in lowered
    )
    checks.append((
        "no link or URL",
        not has_link,
        "no link markers" if not has_link else "contains a link/URL marker",
    ))

    control_chars = [
        ch for ch in line if ord(ch) < 32 or ord(ch) == 127
    ]
    checks.append((
        "no control characters",
        not control_chars,
        "no control chars" if not control_chars
        else f"{len(control_chars)} control char(s) found",
    ))

    has_double_space = "  " in line
    has_tab = "\t" in line
    tidy_spaces = not has_double_space and not has_tab
    checks.append((
        "tidy spacing (no tabs or double spaces)",
        tidy_spaces,
        "single spaces only" if tidy_spaces
        else "tab or double space present",
    ))

    trimmed = line == line.strip()
    checks.append((
        "no leading/trailing spaces",
        trimmed,
        "starts and ends on visible text" if trimmed
        else "leading or trailing space",
    ))

    try:
        encoded = line.encode("utf-8")
        utf8_ok = encoded.decode("utf-8") == line
        detail = f"{len(encoded)} UTF-8 bytes, round-trips cleanly"
    except UnicodeEncodeError as exc:
        utf8_ok = False
        detail = f"encoding failed: {exc}"
    checks.append(("valid UTF-8", utf8_ok, detail))

    grandma_voice = "dear" in line.lower() and "grandma" in line.lower()
    checks.append((
        "sounds like Grandma (dear + sign-off)",
        grandma_voice,
        "voice markers present" if grandma_voice else "voice markers missing",
    ))

    has_number = any(ch.isdigit() for ch in line)
    checks.append((
        "concrete detail (a number)",
        has_number,
        "58 years / $20" if has_number else "no number found",
    ))

    return checks


def main():
    print("Grandma's Funniest One-Liner — entry program")
    print(f"Line: {LINE}")
    print()

    checks = check_line(LINE)
    all_passed = True
    for name, passed, detail in checks:
        status = "PASS" if passed else "FAIL"
        if not passed:
            all_passed = False
        print(f"[{status}] {name}: {detail}")

    if not all_passed:
        print("\nSelf-check failed; nothing written.")
        return 1

    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()

    round_trip = written.rstrip("\n") == LINE
    print(f"\n[{'PASS' if round_trip else 'FAIL'}] round-trip: "
          f"{OUTPUT_PATH} reads back as the exact line")
    if not round_trip:
        print(f"Expected: {LINE!r}")
        print(f"Found:    {written!r}")
        return 1

    # Read-back byte verification: re-read the file as raw bytes and
    # confirm it is exactly the expected UTF-8 payload — no BOM, no
    # CRLF, no trailing blank line, and a strict UTF-8 decode that
    # reproduces the line character-for-character. This catches
    # encoding drift that a text-mode read could silently normalise.
    with open(OUTPUT_PATH, "rb") as handle:
        raw = handle.read()

    expected_bytes = (LINE + "\n").encode("utf-8")
    has_bom = raw.startswith(b"\xef\xbb\xbf")
    has_crlf = b"\r\n" in raw or b"\r" in raw
    byte_exact = raw == expected_bytes

    try:
        decoded = raw.decode("utf-8", errors="strict")
        decode_ok = decoded == LINE + "\n"
        decode_detail = f"strict decode ok, {len(decoded)} chars incl. newline"
    except UnicodeDecodeError as exc:
        decode_ok = False
        decode_detail = f"strict decode failed: {exc}"

    byte_checks = [
        ("no UTF-8 BOM", not has_bom,
         "no BOM" if not has_bom else "BOM present"),
        ("LF line ending only", not has_crlf,
         "LF only" if not has_crlf else "CR/CRLF present"),
        ("raw bytes match expected payload", byte_exact,
         f"{len(raw)} bytes on disk, {len(expected_bytes)} expected"),
        ("strict UTF-8 read-back", decode_ok, decode_detail),
    ]
    for name, passed, detail in byte_checks:
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {name}: {detail}")
        if not passed:
            print(f"Expected bytes: {expected_bytes!r}")
            print(f"Found bytes:    {raw!r}")
            return 1

    print(f"Wrote {OUTPUT_PATH}: {len(LINE)} characters "
          f"({len(LINE.encode('utf-8'))} bytes), limit {MAX_CHARS}.")
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
