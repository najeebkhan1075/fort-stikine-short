# Sultana picture/sound timeline. DUR is the measured
# voice.wav duration; every beat is anchored to words.json (sentence-by-sentence
# estimated timings) and sentences.json (exact sentence starts).
import json
import os
import wave

FPS = 30
_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
VOICE = os.path.join(ROOT, "voice", "voice.wav")


def _voice_dur():
    with wave.open(VOICE, "rb") as w:
        return w.getnframes() / w.getframerate()


DUR = _voice_dur()                       # 67.599 s (measured)
TOTAL = int(round(DUR * FPS))
fr = lambda f: f / FPS

WORDS = json.load(open(os.path.join(ROOT, "voice", "words.json"), encoding="utf-8"))


def word_start(word, occurrence=0):
    """start time of the n-th occurrence of a word in words.json"""
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["start"])


def word_end(word, occurrence=0):
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["end"])


# sentence starts (exact, from sentences.json) -- the reliable anchors
SENT = {0: 0.0, 1: 3.084, 2: 5.45, 3: 9.861, 4: 14.908, 5: 19.098, 6: 22.983, 7: 26.842, 8: 29.898, 9: 33.397, 10: 37.034, 11: 39.98, 12: 44.115, 13: 48.415, 14: 52.439, 15: 56.601, 16: 60.321, 17: 63.433}

# ---- anchors from the narration (words.json / sentences.json) ----
# Legacy names kept so music.py / sfx.py / mix.py need no structural changes.
HOOK_END = SENT[2]                       # 5.729 hook -> setting
SETTING_END = SENT[4]                    # 14.004 dangerous secret
HOOP = SENT[4]
SLIP = SENT[6]                           # nobody tested
BURST_SENT = SENT[9]                     # roll sentence (dropout)
BURST = 34.6                             # final list begins
NOWARN = SENT[5]
BLAST = 35.4                             # capsize completes
WALL = 36.2
GALLONS = SENT[8]
WAVE = 29.9
TEA = SENT[10]
WAKE = SENT[11]
SNAP = 34.6
DIED2 = SENT[14]
LUCKILY = SENT[10]
UNLUCKY = SENT[11]
VAT = SENT[12]
HOOPS = SENT[12]
STRAIN = SENT[12]
BALLOON = SENT[13]
POP = 50.5                              # bookcase tips
AFTER = SENT[14]
CENTURY = SENT[15]
THEATRE = SENT[16]
STILL = SENT[16]
END = DUR

# music dropout: silent from the impact sentence through the deadpan start
QUAKE = BURST_SENT
DROPOUT_START = QUAKE
RETURN = LUCKILY
CRASH = SNAP
BOWL_ANALOGY = BALLOON
LAKE = THEATRE

# music sections (name, start, end) — also the mix level-automation sections.
# "action" is the 2 s build into the burst (snare roll into the dead stop);
# the burst itself is the dropout.
SECTIONS = [
    ("hook", 0.0, HOOK_END),
    ("setting", HOOK_END, SETTING_END),
    ("action", SETTING_END, QUAKE),
    ("dropout", QUAKE, RETURN),
    ("return", RETURN, BOWL_ANALOGY),
    ("bowl", BOWL_ANALOGY, AFTER),
    ("consequence", AFTER, LAKE),
    ("callback", LAKE, DUR),
]


def words(path):
    return json.load(open(path, encoding="utf-8"))
