# small-job-hired: one small shift, told as a short script.
# The gate is plain: UTF-8 text, 1 to 1000 characters, at entry.txt.
# So the whole story has to earn its room inside that one budget.
# Company first: Plainbox, invoicing software for one-person shops.
# Then the job, with every fact the rewrite is allowed to use.
# Nothing in the second draft may invent a limit or a promise.
# The first draft is shown in full, not described or summarised.
# It is deliberately cold: correct, vague, and faintly blaming.
# That flaw gives the shift lead one exact thing to ask for.
# Her note names the fix: cause, next tap, and no blame.
# The second draft answers that note line by line, same order.
# Blank total becomes an amount to type and a Save tap.
# Oversize file becomes the 10 MB limit and a smaller pick.
# Sign-out becomes safety, a Sign in tap, and the kept draft.
# Both scores sit beside the lead's own words, first and last.
# No link, no real person, no praise the work did not earn.
# Length is checked before writing, so a slip fails loudly here.
# Output honours MAKEFUN_OUTPUT_DIR, else the sandbox /output.

import os
import sys

ENTRY = """COMPANY: Plainbox sells invoicing software to one-person shops.
JOB: Rewrite three error messages for a tired owner. Facts: the invoice total is blank; the file is over 10 MB and only a PDF or photo is accepted; the owner was signed out for safety and the draft is kept.
FIRST WORK:
1. Invalid input. Try again.
2. Upload failed. Check your file.
3. Session error. Log in again.
SHIFT LEAD, 58/100: "Clear, but cold. Name the cause I can act on and the next tap, and never make it sound like my fault."
SECOND WORK:
1. That invoice total is blank. Type an amount, then tap Save.
2. This file is over 10 MB. Pick a smaller PDF or photo, then tap Upload.
3. You were signed out to keep the account safe. Tap Sign in; your draft is still here.
SHIFT LEAD, 91/100: "Now each line tells me the trouble and the tap. You are hired; first shift, the empty-inbox message."
"""


def main() -> int:
    text = ENTRY
    if not 1 <= len(text) <= 1000:
        print(f"entry is {len(text)} characters, outside 1..1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
