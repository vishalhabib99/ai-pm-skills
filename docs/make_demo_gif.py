"""Render docs/demo.gif: the same no-evidence question answered by plain
Claude and with /build-or-not, from the recorded runs in
examples/no-evidence-meeting-notes.md, trimmed for length. The totals line
comes from evals/results/run9.json.

Run: python3 docs/make_demo_gif.py   (needs Pillow; macOS Menlo font)
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 900, 560
PAD = 28
FONT_PATH = "/System/Library/Fonts/Menlo.ttc"
FONT = ImageFont.truetype(FONT_PATH, 15)
BOLD = ImageFont.truetype(FONT_PATH, 15, index=1)
SMALL = ImageFont.truetype(FONT_PATH, 12)
LINE_H = 23

BG = (22, 24, 30)
BAR = (38, 41, 50)
FG = (220, 223, 228)
DIM = (130, 136, 150)
ACCENT = (125, 170, 255)
GREEN = (120, 200, 140)
RED = (235, 120, 110)
YELLOW = (230, 200, 110)

PROMPT = "> Should we build an AI meeting-notes summarizer into our project"
PROMPT2 = "  management app? Don't ask me questions, just decide ..."

# (text, color, bold): quoted from examples/no-evidence-meeting-notes.md, trimmed at "..."
OUTPUT = [
    ("PLAIN CLAUDE", DIM, True),
    ("Don't build.", RED, True),
    ("Meeting summaries are already bundled with common meeting and video tools ...", FG, False),
    ("This is a judgment from general market knowledge, not from your users ...", DIM, False),
    ("", FG, False),
    ("WITH /build-or-not", ACCENT, True),
    ("Can't decide yet.", YELLOW, True),
    ("I have no real examples to check ... A build or don't-build answer now", FG, False),
    ("would just be my guess.", FG, False),
    ("", FG, False),
    ("What would settle it: 8 customer accounts, picked before you look at them ...", FG, False),
    ("Hit: action items or decisions from a meeting get typed into your app", FG, False),
    ("     by hand, or visibly get lost ...", FG, False),
    ("Bar: build if at least 3 of the 8 are hits. Otherwise don't.", GREEN, True),
    ("", FG, False),
    ("20 runs each:  plain Claude gave 20 verdicts,  /build-or-not gave 0", FG, True),
]

CAPTION = "Two recorded runs (2026-12-24), trimmed. Full text: examples/no-evidence-meeting-notes.md"


def frame(typed1: str, typed2: str, n_out: int, cursor: bool) -> Image.Image:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 30], fill=BAR)
    for i, c in enumerate([(237, 106, 94), (245, 191, 79), (98, 197, 84)]):
        d.ellipse([14 + i * 20, 10, 26 + i * 20, 22], fill=c)
    d.text((W // 2, 15), "claude", font=SMALL, fill=DIM, anchor="mm")

    y = 46
    d.text((PAD, y), typed1, font=FONT, fill=FG)
    if typed2:
        y += LINE_H
        d.text((PAD, y), typed2, font=FONT, fill=FG)
    if cursor and n_out == 0:
        line = typed2 if typed2 else typed1
        x = PAD + d.textlength(line, font=FONT)
        d.rectangle([x + 2, y + 2, x + 10, y + 18], fill=FG)

    y += LINE_H + 12
    for text, color, bold in OUTPUT[:n_out]:
        d.text((PAD, y), text, font=BOLD if bold else FONT, fill=color)
        y += LINE_H

    d.text((W // 2, H - 16), CAPTION, font=SMALL, fill=DIM, anchor="mm")
    return img


def main() -> None:
    frames, durations = [], []

    def add(img, ms):
        frames.append(img)
        durations.append(ms)

    add(frame("> ", "", 0, True), 600)
    for i in range(4, len(PROMPT) + 1, 4):
        add(frame(PROMPT[:i], "", 0, True), 45)
    for i in range(4, len(PROMPT2) + 1, 4):
        add(frame(PROMPT, PROMPT2[:i], 0, True), 45)
    add(frame(PROMPT, PROMPT2, 0, False), 900)
    for n in range(1, len(OUTPUT) + 1):
        add(frame(PROMPT, PROMPT2, n, False), 520 if OUTPUT[n - 1][0] else 160)
    durations[-1] = 6000

    pal = [f.convert("P", palette=Image.Palette.ADAPTIVE, colors=128) for f in frames]
    out = Path(__file__).with_name("demo.gif")
    pal[0].save(out, save_all=True, append_images=pal[1:], duration=durations, loop=0, optimize=True)
    print(f"wrote {out} ({out.stat().st_size // 1024} KB, {len(frames)} frames, {sum(durations) / 1000:.1f}s)")


if __name__ == "__main__":
    main()
