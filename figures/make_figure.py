"""Render the documented coordinates as a PNG. Requires Inkscape on PATH."""

from pathlib import Path
import subprocess
import sys
from xml.etree import ElementTree as ET

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from verify import MOVES, SOURCE_PIECES, TARGET_PIECES, p, transform


NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
COLORS = ("#f3be6d", "#a7d0d1", "#c1b0d5", "#afcb91")
LABELS = (p(".18", ".34"), p(".29", ".49"), p(".11", ".76"), p(".21", ".13"))
SCALE = 290


def element(parent, tag, **attributes):
    return ET.SubElement(parent, f"{{{NS}}}{tag}", {key.replace("_", "-"): str(value)
                                                    for key, value in attributes.items()})


def text(svg, x, y, label, size, anchor="start", weight="normal", color="#192e30"):
    element(svg, "text", x=x, y=y, fill=color, font_family="DejaVu Sans, sans-serif",
            text_anchor=anchor, font_size=size, font_weight=weight).text = label


def panel(svg, offset, baseline, pieces, labels):
    def screen(vertex):
        x, v = vertex
        return offset + SCALE * float(x), baseline - SCALE * float(v)

    for idx, (piece, label) in enumerate(zip(pieces, labels, strict=True)):
        points = " ".join(f"{x:.8f},{y:.8f}" for x, y in map(screen, piece))
        element(svg, "polygon", points=points, fill=COLORS[idx], stroke="#263d40",
                stroke_width=2.2, stroke_linejoin="round")
        x, y = screen(label)
        text(svg, x, y + 6.5, str(idx + 1), 19, "middle", "bold")


def main():
    svg = ET.Element(f"{{{NS}}}svg", width="1350", height="480", viewBox="0 0 1350 480")
    element(svg, "rect", width=1350, height=480, fill="#ffffff")
    text(svg, 46, 45, "Source triangle", 27, weight="bold")
    text(svg, 423, 45, "Reassembled triangle", 27, weight="bold")
    text(svg, 46, 77, "Physical coordinates shown. Vertical distances are enlarged 10× in both panels.", 17,
         color="#4c6263")

    panel(svg, 53, 421, SOURCE_PIECES, LABELS)
    end_labels = tuple(transform((label,), move)[0] for label, move in zip(LABELS, MOVES))
    panel(svg, 426, 131, TARGET_PIECES, end_labels)

    text(svg, 53, 117, "(0, 1)", 16, "middle")
    text(svg, 53, 450, "(0, 0)", 16, "middle")
    text(svg, 343, 450, "(10, 0)", 16, "middle")
    text(svg, 426, 117, "(0, 0)", 16, "middle")
    text(svg, 1006, 450, "(20, −1)", 16, "middle")
    text(svg, 1296, 450, "(30, −1)", 16, "middle")

    output = HERE / "dissection.png"
    subprocess.run(["inkscape", "--pipe", "--export-type=png", "--export-width=2025",
                    f"--export-filename={output}"], input=ET.tostring(svg), check=True)


if __name__ == "__main__":
    main()
