#!/usr/bin/env python3
"""Count signs of AI writing in a text file.

Finds the words and phrases listed in references/signs.md (by sign number),
counts dashes, and measures sentence length and punctuation variety.
It only finds words: structure (puffery, contrasts across sentences,
triples, vague claims) still needs a human or model reading.
A high count is a reason to look closer, never proof of AI use.

Usage: python scan.py FILE [--all] [--no-hits]
  FILE       .md, .txt or .docx
  --all      show every hit (default: first 8 per sign)
  --no-hits  show only the summary table
Standard library only.
"""
import re
import statistics
import sys
import zipfile
from xml.etree import ElementTree

W = r"\b"

# (sign number, short name, strength, [regex patterns])
SIGNS = [
    (17, "chatbot leftovers", "certain", [
        r"I hope this helps", r"\bCertainly!", r"\bOf course!", r"You'?re absolutely right",
        r"\bWould you like\b", r"\blet me know\b", r"is there anything else",
        r"\bhere(?:'s| is) (?:a|an|the) (?:revised|rewritten|draft|summary|version|breakdown)",
        r"as an AI(?: language)? model", r"as a large language model",
        r"as of my last (?:knowledge|training) update", r"knowledge cut-?off"]),
    (19, "placeholders", "certain", [
        r"\[(?:Insert|Add|Describe|Your|Name|Year|Date|Company|Founder|TBD|TODO|Source|Citation needed)[^\]]{0,60}\]",
        r"\b20\d\d-XX-XX\b", r"\bINSERT_[A-Z_]+", r"example\.com/\w+"]),
    (21, "exposed chatbot citation code", "certain", [r"contentReference\[", r"oaicite"]),
    (27, "chatbot tracking tag in URL", "certain", [
        r"utm_source=(?:chatgpt\.com|openai|copilot\.com)", r"referrer=grok\.com"]),
    (11, "AI vocabulary", "strong in clusters", [
        r"\badditionally\b", r"\balign(?:s|ed|ing)? with\b", r"\bboasts?\b", r"\bbolster(?:s|ed|ing)?\b",
        r"\bcrucial(?:ly)?\b", r"\bdeep dive\b", r"\bdelv(?:e|es|ed|ing)\b",
        r"\bemphasi[sz](?:e|es|ed|ing)\b", r"\benduring\b", r"\benhanc(?:e|es|ed|ing|ement)\b",
        r"\bfoster(?:s|ed|ing)?\b", r"\bgarner(?:s|ed|ing)?\b", r"\bhighlight(?:s|ed|ing)\b",
        r"\binterplay\b", r"\bintricate\b", r"\bintricacies\b", r"\blandscape\b",
        r"\bmeticulous(?:ly)?\b", r"\bpivotal\b", r"\brobust(?:ly)?\b", r"\bshowcas(?:e|es|ed|ing)\b",
        r"\btapestry\b", r"\btestament\b", r"\bunderscor(?:e|es|ed|ing)\b", r"\bvaluable\b",
        r"\bvibrant\b", r"\bnotably\b"]),
    (11, "AI vocabulary, 2026 set", "weak alone", [
        r"\bclearer\b", r"\bdependable\b", r"\bechoed\b", r"\bleverag(?:e|es|ed|ing)\b",
        r"\bmatters\b", r"\bmultifaceted\b", r"\bpractical\b", r"\bprioriti[sz](?:e|es|ed|ing)\b",
        r"\bquietly\b", r"\bsteady\b", r"\buniversally\b"]),
    (1, "puffed significance", "strong", [
        r"\b(?:stands|serves) as (?:a|an|the) (?:testament|reminder|symbol)", r"\bis a (?:testament|reminder)\b",
        r"\b(?:crucial|pivotal|vital|significant|key) (?:role|moment|turning point)\b",
        r"\b(?:underscor|highlight)(?:es|ing|ed|s)? (?:its|their|the) (?:importance|significance)\b",
        r"\breflects? (?:a |the )?broader\b", r"\bsetting the stage for\b", r"\bmark(?:s|ed|ing) a (?:shift|turning point|milestone)\b",
        r"\brepresents? a (?:shift|milestone)\b", r"\bevolving landscape\b", r"\bfocal point\b",
        r"\bindelible mark\b", r"\bdeeply rooted\b", r"\bforms? part of the wider\b",
        r"\b(?:distinction|this|it) (?:matters|is important) because\b", r"\blasting (?:legacy|impact)\b"]),
    (2, "shaped discussions", "medium", [
        r"\bshap(?:e|es|ed|ing) (?:the )?(?:conversations?|discussions?|debates?)\b",
        r"\b(?:wider|broader) (?:discussions?|debates?)\b"]),
    (4, "source 'identifies' the subject", "medium", [
        r"\b(?:identifies|identified|lists|listed|records|recorded|describes|described) (?:him|her|them|it|the \w+) as\b",
        r"\bis listed in\b"]),
    (5, "online presence", "medium", [r"\b(?:social media|digital|online) presence\b"]),
    (6, "'-ing' comment tail", "strong", [
        r",\s+(?:further\s+)?(?:highlighting|underscoring|emphasi[sz]ing|ensuring|reflecting|symboli[sz]ing|"
        r"contributing to|fostering|cultivating|encompassing|enhancing|showcasing|demonstrating|illustrating)\b",
        r"\bvaluable insights?\b", r"\bresonat(?:e|es|ed|ing) with\b"]),
    (7, "vague connection", "medium", [
        r"\bin connection (?:with|to)\b", r"\bconnected (?:with|to)\b", r"\bin association with\b",
        r"\b(?:closely |widely |particularly )?associated with\b"]),
    (8, "vague attribution", "medium", [
        r"\bexperts (?:argue|say|believe|note|suggest)\b", r"\bobservers have\b", r"\b(?:some )?critics argue\b",
        r"\bindustry reports\b", r"\bstudies have shown\b", r"\bresearch (?:has shown|shows)\b",
        r"\bseveral (?:sources|publications|studies|scholars)\b", r"\bwidely (?:regarded|considered|believed|recognized|recognised)\b"]),
    (9, "challenges formula", "medium", [
        r"\bdespite (?:its|these|their|this|the)\b[^.]{0,60}\bchallenges\b", r"\bfaces? (?:several |many |numerous )?challenges\b",
        r"\bfuture (?:outlook|prospects|directions)\b"]),
    (12, "avoiding is/has", "medium", [
        r"\b(?:serves|stands|functions|operates) as\b", r"\bacts as an?\b", r"\brefers to\b",
        r"\b(?:ventured into \w+|began (?:his|her|their|its) career) as\b"]),
    (13, "contrast (negative parallelism)", "strong", [
        r"\bnot only\b", r"\bnot just\b", r"\bnot merely\b", r"\bnot simply\b",
        r"\b(?:isn't|doesn't|aren't) just\b", r"\brather than\b", r"\bit'?s not\b[^.]{0,60}\bit'?s\b",
        r"\bno \w+, no \w+\b"]),
    (18, "hedging disclaimer", "strong", [
        r"\bshould (?:not )?be (?:treated|presented|read|understood|seen|interpreted|regarded|taken) as\b",
        r"\bdoes not (?:by itself |on its own )?(?:establish|prove|demonstrate) that\b",
        r"\bbased on (?:the )?available (?:information|data|evidence|sources)\b",
        r"\b(?:details|information) (?:is|are) (?:limited|scarce)\b",
        r"\bnot widely (?:available|documented|disclosed|known|reported)\b",
        r"\bin the (?:provided|available) (?:sources|search results|information|text)\b",
        r"\bit is (?:important|worth) (?:to note|noting)\b", r"\bit'?s important to note\b",
        r"\bshould not be confused with\b", r"\bmaintains a low profile\b"]),
    (42, "promotional language", "medium", [
        r"\bnestled\b", r"\bin the heart of\b", r"\bgroundbreaking\b", r"\brenowned\b", r"\bdiverse array\b",
        r"\bnatural beauty\b", r"\bcommitment to\b", r"\brich (?:cultural )?heritage\b", r"\bbreathtaking\b",
        r"\bexemplif(?:y|ies|ied)\b", r"\bprofound\b", r"\bseamless(?:ly)?\b", r"\bcutting-edge\b"]),
    (44, "summary closer", "medium", [
        r"(?:^|[.!?]\s+)In (?:summary|conclusion)\b", r"(?:^|[.!?]\s+)Overall,", r"(?:^|[.!?]\s+)Ultimately,",
        r"\bto sum up\b"]),
    (15, "'X, Y, and Z' triple", "weak alone", [
        r"\b\w+(?: \w+)?, \w+(?: \w+)?,? and \w+(?: \w+)?\b"]),
    (0, "stiff word (humans prefer the plain one)", "weak alone", [
        r"\butili[sz](?:e|es|ed|ing|ation)\b", r"\bauthored\b", r"\battempted\b", r"\brelocated\b", r"\bpassed away\b"]),
]

DASH_RE = re.compile("[—–]| -- | - ")


def read_text(path):
    if path.lower().endswith(".docx"):
        ns = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
        with zipfile.ZipFile(path) as z:
            root = ElementTree.fromstring(z.read("word/document.xml"))
        paras = []
        for p in root.iter(ns + "p"):
            paras.append("".join(t.text or "" for t in p.iter(ns + "t")))
        return paras
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = f.read().split("\n")
    out, in_code = [], False
    for line in lines:  # blank out fenced code blocks, keep line numbers
        if line.strip().startswith("```"):
            in_code = not in_code
            out.append("")
            continue
        out.append("" if in_code else re.sub(r"`[^`]*`", "", line))
    return out


def sentence_stats(lines):
    kept = [re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", l) for l in lines
            if l.strip() and not l.lstrip().startswith(("|", "#"))]
    prose = " ".join(kept)
    sents = []
    for l in kept:  # paragraphs and lines are sentence boundaries too
        if not re.search(r"[.!?]", l) or len(l.split()) < 6:
            continue  # headings, captions, table cells, numbers
        sents += [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\[(])", l) if len(s.split()) >= 3]
    lens = [len(s.split()) for s in sents]
    words = len(prose.split())
    return prose, sents, lens, words


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    show_all, no_hits = "--all" in argv, "--no-hits" in argv
    if len(args) != 1:
        print(__doc__)
        return 2
    lines = read_text(args[0])
    prose, sents, lens, words = sentence_stats(lines)
    per_k = lambda n: 1000.0 * n / max(words, 1)
    label = "paragraph" if args[0].lower().endswith(".docx") else "line"

    print(f"File: {args[0]}")
    print(f"Words: {words}   Sentences: {len(sents)}")
    print("Counts are hits per sign; check each in context (technical uses are fine).\n")
    print(f"{'Sign':>4}  {'Name':<42} {'Strength':<19} {'Hits':>5} {'/1000w':>7}")
    results = []
    for num, name, strength, pats in SIGNS:
        rx = re.compile("|".join(f"(?:{p})" for p in pats), re.IGNORECASE)
        hits = []
        for i, line in enumerate(lines, 1):
            for m in rx.finditer(line):
                a, b = max(0, m.start() - 50), min(len(line), m.end() + 50)
                hits.append((i, m.group(0), line[a:b].strip()))
        results.append((num, name, strength, hits))
        if hits:
            n = f"{num}" if num else "K"
            print(f"{n:>4}  {name:<42} {strength:<19} {len(hits):>5} {per_k(len(hits)):>7.1f}")

    dashes = [(i, l) for i, l in enumerate(lines, 1) if DASH_RE.search(l)]
    ndash = sum(len(DASH_RE.findall(l)) for _, l in dashes)
    print(f"{46:>4}  {'em/en dashes or spaced hyphens':<42} {'weak alone':<19} {ndash:>5} {per_k(ndash):>7.1f}")

    print("\nSentence rhythm (sign 46, newest models; sign 11, GPT-6 note):")
    if lens:
        sd = statistics.pstdev(lens)
        share = sum(8 <= n <= 20 for n in lens) / len(lens)
        print(f"  mean {statistics.mean(lens):.1f} words, sd {sd:.1f}, shortest {min(lens)}, longest {max(lens)}, "
              f"{share:.0%} of sentences have 8-20 words")
        if len(lens) >= 15 and sd < 5 and share > 0.8:
            print("  -> very even sentence length: vary it (a sign of the newest models)")
    punct = {k: prose.count(k) for k in [";", ":", "(", "?", "!"]}
    print("  per 1000 words: " + ", ".join(f"'{k}' {per_k(v):.1f}" for k, v in punct.items()))
    if words > 300 and sum(punct.values()) == 0:
        print("  -> only commas and full stops: little punctuation variety (sign 46)")

    if not no_hits:
        limit = None if show_all else 8
        for num, name, strength, hits in results:
            if not hits:
                continue
            n = f"sign {num}" if num else "section K"
            print(f"\n== {n}: {name} ({strength}), {len(hits)} hit(s)")
            for i, word, ctx in hits[:limit]:
                print(f"  {label} {i}: [{word}]  ...{ctx}...")
            if limit and len(hits) > limit:
                print(f"  ... {len(hits) - limit} more (use --all)")
        if dashes:
            print(f"\n== sign 46: dashes, {ndash} found")
            for i, l in dashes[: (None if show_all else 8)]:
                m = DASH_RE.search(l)
                print(f"  {label} {i}: ...{l[max(0, m.start() - 50):m.end() + 50].strip()}...")
    return 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    sys.exit(main(sys.argv[1:]))
