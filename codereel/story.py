"""Stage 2 — Story (Story Director's tool). Inputs: topic | story text | transcript | URL.
Gemini writes the story when GEMINI_API_KEY is set; otherwise an offline builder does (honest, simpler output).
Output: story.json (title, hook, lines, shots with kit/style/reason, style plan) + STORY.md."""
import html, json, os, re, time, urllib.error, urllib.request
from pathlib import Path
from .config import KITS
from .util import jsave, log

WPS = 2.5  # ~150 words per minute
MODE_KIT = {1: "mg", 2: "cab", 3: "lemo", 4: "stickman"}
DEFAULT_STYLE = {"mg": "09-bauhaus", "cab": "clawd", "lemo": "halftone-dossier", "stickman": "B1"}
EMOTIONS = [("sad|lost|alone|dark|died|fail", "sad"), ("storm|fear|danger|afraid|scary", "scared"),
            ("idea|discover|found|realis|realiz", "idea"), ("win|joy|happy|home|light|hope", "hopeful"),
            ("why|how|what|question|\\?", "thinking"), ("angry|fight|war", "angry"), ("wow|amazing|incredible", "surprised")]
KIT_RULES = [("cab", r"\b(he|she|i|we|they|friend|feel|felt|heart|cat|dog|kid|child|character|lonely|happy|sad)\b",
              "a character acting a feeling — ClaudeAnimationBase's Clawd acts 31 emotions"),
             ("mg", r"\b(\d+%?|percent|million|billion|data|growth|chart|fast|speed|number|top \d+|list)\b",
              "numbers, data or kinetic words — mg-styles-15 motion design"),
             ("lemo", r"\b(19\d\d|20\d\d|18\d\d|history|war|news|archive|empire|ancient|century|document|report)\b",
              "history, news or documentary material — lemo-opuscar film styles"),
             ("stickman", r"\b(how|why|step|explain|because|works|learn|tip|guide|mistake)\b",
              "an explainer beat — stickman-video-director")]


def styles(kitname):
    if kitname == "mg":
        d = KITS / "mg-styles-15/demos"
        return sorted(p.name for p in d.iterdir() if (p / "index.html").exists()) if d.exists() else []
    if kitname == "lemo":
        d = KITS / "lemo-opuscar/styles"
        return sorted(p.name for p in d.iterdir() if (p / "demo/index.html").exists()) if d.exists() else []
    if kitname == "stickman":
        return ["B1", "B2", "B3", "B4", "B5", "B6"]
    if kitname == "cab":
        return ["clawd"]
    return []


def _sentences(text):
    text = re.sub(r"\s+", " ", text).strip()
    parts = re.split(r"(?<=[.!?])\s+", text)
    out, buf = [], ""
    for s in parts:
        buf = f"{buf} {s}".strip()
        if len(buf.split()) >= 6:
            out.append(buf)
            buf = ""
    if buf:
        out.append(buf) if not out else out.__setitem__(-1, out[-1] + " " + buf)
    return out


def _from_url(url):
    req = urllib.request.Request(url, headers={"User-Agent": "CodeReel-Studio/0.1 (+https://github.com/Maliot100X/CodeReel-Studio)"})
    raw = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
    title = html.unescape(re.search(r"<title[^>]*>(.*?)</title>", raw, re.S | re.I).group(1).strip()) if re.search(r"<title", raw, re.I) else url
    paras = [html.unescape(re.sub(r"<[^>]+>", "", p)).strip() for p in re.findall(r"<p[^>]*>(.*?)</p>", raw, re.S | re.I)]
    paras = [p for p in paras if len(p.split()) > 8]
    return title, " ".join(paras[:12])


def _offline_topic(topic, seconds):
    t = topic.strip().rstrip(".")
    lines = [f"Nobody tells the real story of {t}.",
             f"Here is {t}, told in one minute.",
             f"It starts small: one idea, one person, one moment nobody noticed.",
             f"Then the pressure builds, and the easy answer stops working.",
             f"The turning point comes when someone asks the right question.",
             f"That question changes how {t} works, step by step.",
             f"And the result reaches far beyond where it began.",
             f"So next time you hear about {t}, remember the part nobody tells.",
             f"Follow for the next story."]
    return f"{t[:1].upper()}{t[1:]}", lines


def _gemini(brief, seconds):
    key = os.environ.get("GEMINI_API_KEY")
    model = os.environ.get("CODEREEL_GEMINI_MODEL", "gemini-2.5-flash")
    src = brief.get("topic") or brief.get("text") or ""
    n = max(5, round(seconds / 5))
    prompt = (f"Write a {seconds:.0f}-second short-video voiceover of about {int(seconds * WPS)} words in total, as JSON "
              f'{{"title":str,"lines":[str,...]}} with exactly {n} lines. Line 1 is a hook of 6-9 words; every other line is '
              "one sentence of 11-16 words. Storytelling: setup, rising tension, turn, payoff, call to follow. "
              "Factual topics: only claims you are confident in. Source material:\n" + src[:12000])
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"responseMimeType": "application/json",
             "responseSchema": {"type": "OBJECT", "required": ["title", "lines"], "properties": {"title": {"type": "STRING"},
                                "lines": {"type": "ARRAY", "items": {"type": "STRING"}, "minItems": n, "maxItems": n}}}}}).encode()
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                 data=body, headers={"Content-Type": "application/json", "x-goog-api-key": key})
    for wait in (0, 4, 10, 20):  # backoff on rate limits
        try:
            time.sleep(wait)
            r = json.loads(urllib.request.urlopen(req, timeout=120).read())
            break
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 503) or wait == 20:
                raise
    d = json.loads(r["candidates"][0]["content"]["parts"][0]["text"])
    return d["title"], d["lines"]


ROTATE = ["mg", "stickman", "lemo", "cab"]
STYLE_ROTATION = {"mg": ["09-bauhaus", "10-synthwave", "01-flat-vector", "05-cel-boil", "12-aurora-glass"],
                  "lemo": ["halftone-dossier", "comic-history", "caption-news", "briefing-board"], "stickman": ["B1", "B3"], "cab": ["clawd"]}


def _kit_for(text, mode, i=0, prev=None):
    if mode in MODE_KIT:
        return MODE_KIT[mode], f"mode {mode} uses one kit for every shot"
    low = text.lower()
    for k, rx, why in KIT_RULES:
        if re.search(rx, low) and k != prev:
            return k, why
    k = ROTATE[i % len(ROTATE)]
    k = ROTATE[(i + 1) % len(ROTATE)] if k == prev else k
    return k, "no strong cue: Mix-all rotates kits so the film keeps changing texture"


def _emotion(text):
    for rx, e in EMOTIONS:
        if re.search(rx, text.lower()):
            return e
    return "neutral"


def build(brief, out_dir):
    """brief: {topic|text|transcript|url, seconds, mode, style, lines_at?}"""
    seconds = float(brief.get("seconds", 60))
    mode = int(brief.get("mode", 5))
    engine = "offline"
    if brief.get("url"):
        title, text = _from_url(brief["url"])
        brief = {**brief, "text": text, "title": title}
    if brief.get("lines_verbatim"):
        engine, title, lines = "verbatim", brief.get("title") or brief["lines_verbatim"][0][:60], list(brief["lines_verbatim"])
    elif os.environ.get("GEMINI_API_KEY") and not brief.get("verbatim"):
        try:
            best = None
            for attempt in range(3):  # ask again when the script is far from the target length
                title, lines = _gemini(brief, seconds)
                words = sum(len(l.split()) for l in lines)
                if best is None or abs(words - seconds * WPS) < abs(best[2] - seconds * WPS):
                    best = (title, lines, words)
                if abs(words / WPS - seconds) <= 0.25 * seconds:
                    break
            title, lines, _ = best
            engine = "gemini"
        except Exception as e:  # fall back, say so
            log(f"Gemini story failed ({type(e).__name__}); using the offline builder")
            title, lines = None, None
    if engine == "offline":
        if brief.get("text"):
            title = brief.get("title") or brief["text"].split(".")[0][:60]
            lines = _sentences(brief["text"])
        else:
            title, lines = _offline_topic(brief["topic"], seconds)
        if not brief.get("verbatim"):  # trim to the target length
            keep, words = [], 0
            for l in lines:
                if words + len(l.split()) > seconds * WPS and keep:
                    break
                keep.append(l)
                words += len(l.split())
            lines = keep
    shots, prev, used = [], None, {}
    for i, line in enumerate(lines, 1):
        k, why = _kit_for(line, mode, i, prev)
        prev = k
        if mode in MODE_KIT and brief.get("style"):
            st = brief["style"]
        elif mode == 5:
            rot = [x for x in STYLE_ROTATION[k] if x in styles(k)] or [DEFAULT_STYLE[k]]
            st = rot[used.get(k, 0) % len(rot)]
            used[k] = used.get(k, 0) + 1
        else:
            st = DEFAULT_STYLE[k]
        words = re.sub(r"[^\w' ]", "", line).split()
        shots.append({"id": f"s{i:02d}", "line": f"l{i:02d}", "text": line, "est_dur": round(max(1.5, len(line.split()) / WPS), 2),
                      "on_screen": " ".join(words[:4]).upper(), "visual": line, "emotion": _emotion(line),
                      "kit": k, "style": st, "reason": why,
                      **({"at": brief["lines_at"][i - 1]} if brief.get("lines_at") else {})})
    story = {"title": title, "engine": engine, "mode": mode, "seconds_target": seconds,
             "hook": lines[0] if lines else "", "lines": [{"id": s["line"], "text": s["text"]} for s in shots],
             "shots": shots, "style_plan": {"transition": ["concat.whip-pan", "concat.light-leak-transition", "concat.dissolve"],
                                             "music": "code-made bed", "caption_style": {"vertical": "concat.pop", "wide": "concat.karaoke"}}}
    problems = validate(story, strict=not brief.get("verbatim"))
    story["validation"] = problems or "ok"
    out = Path(out_dir)
    jsave(out / "story.json", story)
    md = [f"# {title}", "", f"Engine: {engine} · mode {mode} · target {seconds:.0f} s", "", "| # | Line | Kit · style | Why | Emotion |", "|---|---|---|---|---|"]
    md += [f"| {s['id']} | {s['text']} | {s['kit']} · {s['style']} | {s['reason']} | {s['emotion']} |" for s in shots]
    (out / "STORY.md").write_text("\n".join(md) + "\n")
    return story


def validate(story, strict=True):
    p = []
    if not story["lines"]:
        p.append("no lines")
    if story["lines"] and len(story["hook"].split()) > 12:
        p.append("hook longer than ~3 s (12 words)")
    if strict and len(story["shots"]) < 5:
        p.append("fewer than 5 shots")
    est = sum(s["est_dur"] for s in story["shots"])
    if strict and abs(est - story["seconds_target"]) > 0.35 * story["seconds_target"]:
        p.append(f"estimated length {est:.0f} s far from target {story['seconds_target']:.0f} s")
    for s in story["shots"]:
        if not s.get("kit") or not s.get("reason"):
            p.append(f"{s['id']} lacks kit/reason")
    return p
