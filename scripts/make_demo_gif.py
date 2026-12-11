"""Run real scans and draw the captured terminal output as docs/demo-scan.gif.

Usage: python scripts/make_demo_gif.py   (needs Pillow, which tracefault itself does not use)
"""

from __future__ import annotations

import subprocess
import sys
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SCANS = [
    ["examples/otel_genai.json"],
    ["examples/phoenix-spans.json", "--quiet"],
    ["examples/otel_genai.json", "--fail-on", "timeout", "--quiet"],
]


def main() -> int:
    frames: list[Image.Image] = []
    font = ImageFont.load_default(size=14)
    canvas = Image.new("RGB", (860, 460), "#011627")
    pen = ImageDraw.Draw(canvas)
    y = 14
    for args in SCANS:
        p = subprocess.run(  # noqa: S603 (fixed argv)
            [sys.executable, "-m", "tracefault.cli", "scan", *args],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=60,
        )
        command = "$ tracefault scan " + " ".join(args) + "; echo $?"
        for color, lines in (
            ("#7fdbca", [command]),
            ("#d6deeb", [*p.stdout.splitlines(), str(p.returncode)]),
        ):
            for line in lines:
                for part in textwrap.wrap(line, 112, subsequent_indent="    "):
                    pen.text((14, y), part, font=font, fill=color)
                    y += 21
            frames.append(canvas.copy())
        y += 12
    if y > canvas.height:
        raise SystemExit(f"the output needs {y} pixels, the picture has {canvas.height}")
    palette = frames[-1].quantize(colors=32)
    small = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in frames]
    out = ROOT / "docs" / "demo-scan.gif"
    small[0].save(out, save_all=True, append_images=small[1:], duration=[900, 2200] * 2 + [900, 6000], loop=0)
    print(f"wrote {out} ({out.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
