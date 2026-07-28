#!/usr/bin/env python3
"""Flag AI-slop patterns in a draft, with line numbers.

Lexicon and patterns adapted from Peter Yang's no-ai-slop skill
(https://github.com/petergyang/no-ai-slop), MIT licensed.

Severities:
    hard    cut it, no judgment needed. Blocks the review round.
    review  context-dependent. A human or the editing agent decides, and may keep it.

Usage:
    python3 slopcheck.py draft.md [more.md ...] [--json] [--hard-only]

Exit codes: 0 clean or review-only, 1 hard findings present, 2 bad input.
"""

import argparse
import json
import re
import sys
from pathlib import Path

# --- lexicon -------------------------------------------------------------

BANNED_WORDS = [
    "delve", "foster", "leverage", "utilize", "facilitate", "empower", "streamline",
    "robust", "cutting-edge", "paradigm shift", "game changer", "game-changer",
    "this changes everything", "tapestry", "realm", "beacon", "multifaceted",
    "meticulous", "intricate", "paramount", "transformative", "elevate", "embark",
    "supercharge", "harness", "ever-evolving", "seamless", "seamlessly", "revolutionary",
    "unlock the power", "in the ever-changing",
]

EMPTY_PHRASES = [
    "it's worth noting", "it is worth noting", "it's important to note",
    "at the end of the day", "when it comes to", "at its core", "in today's world",
    "in the age of", "in the world of", "the reality is", "the truth is",
    "in terms of", "with regard to", "in order to", "going forward",
    "in this article", "let's dive in", "dive deep into", "navigate the complexities",
]

EMPTY_ADVERBS = [
    "just", "literally", "honestly", "simply", "actually", "truly",
    "fundamentally", "importantly", "crucially", "inherently", "inevitably",
]

# Technical collocations that share a word with the banned lexicon but are not slop.
# Keyed by banned word, value is a regex matched against the surrounding line.
EXCEPTIONS = {
    "harness": r"\b(?:eval|evals|test|testing|agent|training)\s+harness\b",
    "realm": r"\brealm\b(?=\s*(?:name|id|configuration|=|:))",  # auth realms
    "elevate": r"\belevate(?:d)?\s+(?:privileges|permissions|access)\b",
}

# (name, regex, severity, fix)
PATTERNS = [
    ("em dash", r"—", "hard",
     "house rule is zero em dashes; use a comma, colon, period, or parentheses"),
    ("binary contrast", r"\b(?:it'?s|this is|that'?s|they'?re)\s+not\s+(?:just\s+)?[^.;!?]{2,45}[,.]\s*(?:it'?s|but|they'?re)\b", "hard",
     "state the second half directly and drop the negation"),
    ("binary contrast", r"\bthe\s+(?:question|problem|issue|point)\s+is\s?n'?t\b", "hard",
     "state what the question is, without the setup"),
    ("negative listing", r"\bnot\s+an?\s+[^.;!?]{1,30}\.\s+Not\s+an?\s+", "hard",
     "just say what it is"),
    ("throat-clearing opener", r"\b(?:here'?s the thing|here'?s what i mean|let me be clear|i'?ll be honest|the uncomfortable truth is|let'?s be honest)\b", "hard",
     "cut it and state the point"),
    ("faux-insight setup", r"\b(?:what (?:most|so many) people get wrong|here'?s what nobody tells you|the part (?:everyone|most people) miss(?:es)?|this is the part most people skip|nobody talks about)\b", "hard",
     "cut the setup and let the claim stand alone"),
    ("superficial analysis", r",\s+(?:highlighting|underscoring|reflecting|showcasing|demonstrating|signaling|signalling|emphasizing)\b", "hard",
     "replace with the concrete consequence for the reader"),
    ("importance puffery", r"\b(?:stands as a testament|marks a pivotal moment|plays a (?:vital|crucial|key) role|solidifies its position|underscores its significance|is a testament to)\b", "hard",
     "state the fact and let the reader judge whether it matters"),
    ("weasel attribution", r"\b(?:experts agree|industry reports suggest|many argue|widely regarded as|studies show|research shows|it is widely believed)\b", "hard",
     "name the source or cut the claim"),
    ("rhetorical setup", r"\b(?:what if i told you|think about it:|plot twist:|sound familiar\?|here'?s the kicker)\b", "hard",
     "drop it and make the point"),
    ("summary-recap ending", r"^\s*(?:>|[-*]\s+)?(?:in conclusion|ultimately,|overall,|to sum up|to wrap up|in summary)\b", "hard",
     "end on the last concrete point, takeaway, or next action"),
    ("dramatic fragmentation", r"\bthat'?s it\.\s+that'?s (?:the whole|it)\b", "hard",
     "use a complete sentence"),
    ("emoji heading", r"^#{1,6}\s+.*[\U0001F300-\U0001FAFF☀-➿⬀-⯿]", "hard",
     "remove the emoji from the heading"),
    ("fake-strong verb", r"\b(?:serves as|acts as)\s+an?\s+(?:centralized\s+)?(?:hub|platform|solution|framework)\b", "review",
     "prefer 'is' or 'has' and say what it actually does"),
    ("colon reveal", r"^[A-Z][^.!?:\n]{8,60}:\s+[a-z]", "review",
     "if this is fake drama, rewrite as a plain sentence; labels and lists are fine"),
    ("weak verb phrase", r"\b(?:made a decision|has the ability to|provides the capability|conduct an analysis|perform a review)\b", "review",
     "use the direct verb: decided, can, analyze, review"),
    ("decorative bold", r"(?<![*\n])\*\*[^*\n]{1,40}\*\*(?![:*])(?=[^\n]*\w)", "review",
     "bold mid-sentence for emphasis is usually noise; keep it for labels"),
]


def scan_text(text, hard_only=False):
    findings = []
    lines = text.splitlines()

    def add(line_no, name, matched, severity, fix):
        if hard_only and severity != "hard":
            return
        findings.append({
            "line": line_no, "pattern": name, "severity": severity,
            "match": matched.strip()[:90], "fix": fix,
        })

    in_code = False
    for i, line in enumerate(lines, 1):
        if line.lstrip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue

        for word in BANNED_WORDS:
            exempt = EXCEPTIONS.get(word)
            if exempt and re.search(exempt, line, re.I):
                continue
            for m in re.finditer(r"(?<![\w-])" + re.escape(word) + r"(?![\w-])", line, re.I):
                add(i, "banned word", m.group(0), "hard", f"cut or replace '{word}'")
        for phrase in EMPTY_PHRASES:
            for m in re.finditer(re.escape(phrase), line, re.I):
                add(i, "empty phrase", m.group(0), "hard", "cut it; it delays the point")
        for adv in EMPTY_ADVERBS:
            for m in re.finditer(r"\b" + re.escape(adv) + r"\b", line, re.I):
                add(i, "often-empty adverb", m.group(0), "review",
                    f"cut '{adv}' unless it carries real emphasis or the writer's rhythm")
        for name, rx, sev, fix in PATTERNS:
            flags = re.I | (re.M if rx.startswith("^") else 0)
            for m in re.finditer(rx, line, flags):
                add(i, name, m.group(0), sev, fix)

    return findings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--hard-only", action="store_true")
    args = ap.parse_args()

    all_findings, hard_total = {}, 0
    for name in args.files:
        path = Path(name)
        if not path.is_file():
            print(f"ERROR: not a file: {path}", file=sys.stderr)
            sys.exit(2)
        found = scan_text(path.read_text(errors="replace"), args.hard_only)
        all_findings[str(path)] = found
        hard_total += sum(1 for f in found if f["severity"] == "hard")

    if args.json:
        print(json.dumps(all_findings, indent=2))
    else:
        for fname, found in all_findings.items():
            hard = [f for f in found if f["severity"] == "hard"]
            review = [f for f in found if f["severity"] == "review"]
            print(f"\n{fname}: {len(hard)} hard, {len(review)} review")
            for f in sorted(found, key=lambda x: (x["severity"] != "hard", x["line"])):
                tag = "HARD  " if f["severity"] == "hard" else "review"
                print(f"  {tag} {fname}:{f['line']}  [{f['pattern']}] \"{f['match']}\"")
                print(f"         fix: {f['fix']}")
        print(f"\n{hard_total} hard finding(s). "
              + ("Blocked: fix these before scoring." if hard_total else "Clear to score."))

    sys.exit(1 if hard_total else 0)


if __name__ == "__main__":
    main()
