"""Small lexical checker for policy answer claims."""
from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

_WORD = re.compile(r"[a-z0-9]+", re.I)
_SENTENCE = re.compile(r"(?<=[.!?])\s+|\n+")
_STOP = set("a an the and or but if then than is are was were be been being to of in on at for from with by as it this that these those may can could should would will must do does did not no yes only also".split())

@dataclass
class ClaimVerdict:
    claim: str
    verdict: str
    evidence: list[str]
    note: str


def _tokens(text: str) -> set[str]:
    return {w.lower() for w in _WORD.findall(text) if w.lower() not in _STOP and len(w) > 1}


def split_claims(answer: str) -> list[str]:
    """Split answer into sentence-like claims, preserving useful clause boundaries."""
    claims = []
    for sentence in _SENTENCE.split(answer.strip()):
        for part in re.split(r"\s+(?:but|however|although|while)\s+", sentence, flags=re.I):
            part = part.strip(" \t-•")
            if part:
                claims.append(part)
    return claims


def check_claims(reference: str, answer: str) -> list[ClaimVerdict]:
    """Return heuristic evidence verdicts for each sentence/clause in answer.

    supported = strong lexical overlap with a reference sentence;
    mixed = partial overlap (potentially supported, but insufficiently clear);
    unsupported = little or no overlap. This is a triage aid, not entailment proof.
    """
    sources = [s.strip() for s in _SENTENCE.split(reference) if s.strip()]
    source_tokens = [_tokens(s) for s in sources]
    out = []
    for claim in split_claims(answer):
        words = _tokens(claim)
        ranked = sorted(((len(words & st) / max(1, len(words)), i) for i, st in enumerate(source_tokens)), reverse=True)
        score, idx = ranked[0] if ranked else (0.0, -1)
        evidence = [sources[idx]] if idx >= 0 and score >= 0.25 else []
        if score >= 0.55:
            verdict, note = "supported", "Strong wording overlap with the cited reference sentence."
        elif score >= 0.25:
            verdict, note = "mixed", "Some wording overlaps, but this checker cannot confirm the full claim."
        else:
            verdict, note = "unsupported", "No sufficiently similar reference sentence was found."
        out.append(ClaimVerdict(claim, verdict, evidence, note))
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Check answer claims against a reference text (lexical heuristic).")
    parser.add_argument("--reference", type=Path, help="Text file containing policy/reference")
    parser.add_argument("--answer", type=Path, help="Text file containing AI answer")
    parser.add_argument("--demo", action="store_true", help="Run the three bundled examples")
    args = parser.parse_args()
    if args.demo:
        from examples.cases import CASES
        for name, ref, answer in CASES:
            print(f"\n## {name}")
            print(json.dumps([asdict(v) for v in check_claims(ref, answer)], indent=2))
        return
    if not args.reference or not args.answer:
        parser.error("provide --reference and --answer, or use --demo")
    result = check_claims(args.reference.read_text(encoding="utf-8"), args.answer.read_text(encoding="utf-8"))
    print(json.dumps([asdict(v) for v in result], indent=2))

if __name__ == "__main__":
    main()
