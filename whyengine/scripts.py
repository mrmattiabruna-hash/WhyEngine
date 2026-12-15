"""Module 2: 30-60s script structure + linter. Drafting is done by Claude/you into a JSON
spec (no paid LLM call); this validates it and computes timing."""
import json, re
WPS = 2.6  # words/sec of a typical ElevenLabs narration

def lint(sp):
    errs = []
    words = " ".join(sp["beats"]).split()
    dur = len(words)/WPS
    if not 30 <= dur <= 60: errs.append(f"duration {dur:.0f}s outside 30-60s")
    if len(sp["beats"][0].split()) > 14: errs.append("first line over 14 words")
    if not sp["beats"][0].rstrip().endswith(("?","!",".")): errs.append("first line unpunctuated")
    if not sp["beats"][-1].strip().endswith("?") and "payoff" not in sp: errs.append("no payoff/question")
    if len(sp["on_screen"]) != len(sp["beats"]): errs.append("on_screen must match beats 1:1")
    if any(len(t.split()) > 6 for t in sp["on_screen"]): errs.append("on-screen text over 6 words")
    return errs, round(dur,1)

def load(path):
    sp = json.load(open(path)); errs, dur = lint(sp); return sp, errs, dur
