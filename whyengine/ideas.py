"""Module 1: topic queue for three series, hook formulas, scoring. Stdlib only."""
import json, pathlib, datetime

DATA = pathlib.Path(__file__).resolve().parent.parent / "data" / "ideas.json"

SERIES = {
    "how_did_it": "How Did It?",      # how famous events/disasters happened
    "why_science": "Why Does It?",    # everyday science whys
    "why_history": "Why Did They?",   # history whys
}

HOOKS = {
    "myth":     "Everything you were told about {x} is wrong.",
    "tiny":     "One tiny mistake caused {x}.",
    "nobody":   "Nobody could explain {x}... until now.",
    "minutes":  "{x} took just {n} minutes. Here's how.",
    "question": "The real reason behind {x} is stranger than you think.",
}

def load():
    return json.loads(DATA.read_text()) if DATA.exists() else []

def save(items):
    DATA.parent.mkdir(exist_ok=True)
    DATA.write_text(json.dumps(items, indent=2))

def score(i):
    """0-100. Inputs 1-5 rated by user/analytics: curiosity, visual, evergreen, novelty.
    analytics_boost (-10..+10) is filled in by module 7."""
    s = (i["curiosity"]*3 + i["visual"]*2 + i["evergreen"] + i["novelty"]*2) / 40 * 100
    return round(max(0, min(100, s + i.get("analytics_boost", 0))), 1)

def add(series, topic, hook="question", curiosity=3, visual=3, evergreen=3, novelty=3, **fmt):
    assert series in SERIES and hook in HOOKS
    items = load()
    it = dict(id=len(items)+1, series=series, topic=topic, hook=hook,
              hook_line=HOOKS[hook].format(x=topic, **fmt),
              curiosity=curiosity, visual=visual, evergreen=evergreen, novelty=novelty,
              status="queued", added=datetime.date.today().isoformat())
    it["score"] = score(it); items.append(it); save(items); return it

def queue(series=None):
    return sorted((i for i in load() if i["status"]=="queued" and (not series or i["series"]==series)),
                  key=lambda i: -i["score"])

SEED = [
 ("how_did_it","the sinking of the Titanic","tiny",5,5,5,2),
 ("how_did_it","the Chernobyl explosion","nobody",5,4,4,3),
 ("how_did_it","the Challenger disaster","myth",5,4,4,3),
 ("why_science","blue skies and red sunsets","question",4,5,5,2),
 ("why_science","why you can't tickle yourself","question",4,3,5,3),
 ("why_history","the fall of Rome","myth",4,3,5,2),
]
def seed():
    if load(): return
    for s,t,h,c,v,e,n in SEED: add(s,t,h,c,v,e,n)
