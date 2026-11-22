#!/usr/bin/env python3
"""Count requirements smells in the PRD of the 5 DevBench Java repos.

Smell categories follow Femmer et al., "Rapid quality assurance with Requirements
Smells", JSS 123 (2017), whose smells are derived from ISO/IEC/IEEE 29148. The word
lists below are our own, short lexicons for these categories (not the lexicons of the
paper's tool), so counts are indicative only.

Usage: python3 prd_smells.py [DEVEVAL_DIR]   (default: ../../../DevEval)
Reads each PRD straight from git at commit bb593c1f, prints a CSV to stdout.
"""
import re
import subprocess
import sys
from pathlib import Path

COMMIT = "bb593c1f"
REPOS = ["idcenter", "java_heap", "image-similarity", "redis-cache", "Actor_relationship_game"]

SMELLS = {
    # loopholes / weak commitment: the requirement may or may not apply
    "loophole": r"\b(possibly|potentially|could|may|might|if possible|as appropriate|where applicable|aim to|should aim)\b",
    # ambiguous adverbs and adjectives: quality words without a measure
    "ambiguous_adj_adv": r"\b(effective(ly)?|efficient(ly)?|accurate(ly)?|appropriate(ly)?|significant(ly)?|"
                         r"quick(ly)?|fast|high|easy|easily|robust(ly)?|seamless(ly)?|flexible|proper(ly)?|"
                         r"reliable|reliably|successful(ly)?|correct(ly)?|detailed|clear)\b",
    # subjective language: depends on the reader's opinion
    "subjective": r"\b(user-friendly|intuitive|sophisticated|pivotal|crucial|powerful|ideal|advanced|"
                  r"well-documented|well-structured|well-organized)\b",
    # open-ended, non-verifiable terms
    "open_ended": r"\b(various|etc|and more|a wide range|diverse|different|any)\b",
    # superlatives and comparatives without a reference point
    "comparative_superlative": r"\b(better|faster|best|fastest|most|minimi[sz]ing|maximi[sz]ing)\b",
}


def prd_text(deveval: Path, repo: str) -> str:
    path = f"benchmark_data/java/{repo}/docs/PRD.md"
    return subprocess.run(["git", "-C", str(deveval), "show", f"{COMMIT}:{path}"],
                          check=True, capture_output=True, text=True, encoding="utf-8").stdout


def acceptance_section(text: str) -> str:
    """Text under the '# Acceptance Criteria' heading, up to the next level-1 heading."""
    m = re.search(r"^# Acceptance Criteria\s*$(.*?)(?=^# |\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def count(text: str) -> dict:
    low = text.lower()
    return {k: len(re.findall(p, low)) for k, p in SMELLS.items()}


def main() -> None:
    deveval = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[3] / "DevEval"
    cols = list(SMELLS)
    print("repo,phan,so_tu," + ",".join(cols) + ",tong,tong_tren_100_tu")
    for repo in REPOS:
        text = prd_text(deveval, repo)
        for part, body in (("toan_bo", text), ("acceptance", acceptance_section(text))):
            words = len(re.findall(r"[A-Za-z]+", body))
            c = count(body)
            total = sum(c.values())
            per100 = f"{100 * total / words:.1f}" if words else "0"
            print(f"{repo},{part},{words}," + ",".join(str(c[k]) for k in cols) + f",{total},{per100}")


if __name__ == "__main__":
    main()
