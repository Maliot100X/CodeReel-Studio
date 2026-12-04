"""Stage 7 — Music bed: code-made, royalty-free (numpy synth: soft pad chords + pulse), mood from the story."""
import wave
import numpy as np

CHORDS = {"hopeful": [[60, 64, 67], [57, 60, 64], [65, 69, 72], [67, 71, 74]],
          "sad": [[57, 60, 64], [53, 57, 60], [60, 64, 67], [55, 59, 62]],
          "tense": [[57, 60, 63], [58, 62, 65], [57, 60, 64], [56, 59, 62]]}


def bed(out_wav, seconds, mood="hopeful", bpm=84, sr=48000):
    t = np.arange(int(seconds * sr)) / sr
    beat = 60 / bpm
    bar = beat * 4
    prog = CHORDS.get(mood, CHORDS["hopeful"])
    sig = np.zeros_like(t)
    for i in range(int(seconds / bar) + 1):
        a, b = int(i * bar * sr), int(min(seconds, (i + 1) * bar) * sr)
        if a >= len(t):
            break
        tt = t[a:b] - t[a]
        env = np.minimum(1, tt / 0.8) * np.minimum(1, (bar - tt) / 0.6)
        for n in prog[i % len(prog)]:
            f = 440 * 2 ** ((n - 69) / 12)
            sig[a:b] += env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt + 0.5)) / 6
        f0 = 440 * 2 ** ((prog[i % len(prog)][0] - 24 - 69) / 12)
        for k in range(4):  # soft bass pulse
            s0 = a + int(k * beat * sr)
            seg = t[s0:min(b, s0 + int(0.5 * sr))] - t[s0] if s0 < b else np.array([])
            sig[s0:s0 + len(seg)] += 0.35 * np.exp(-seg * 6) * np.sin(2 * np.pi * f0 * seg)
    fade = np.minimum(1, np.minimum(t / 1.5, (seconds - t) / 2.0))
    sig = sig * fade
    sig = 0.5 * sig / (np.abs(sig).max() + 1e-9)
    st = (np.stack([sig, np.roll(sig, int(0.012 * sr))], 1) * 32767).astype("<i2")
    with wave.open(str(out_wav), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(st.tobytes())
    return out_wav
