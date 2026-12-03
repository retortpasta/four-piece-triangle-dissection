# Two triangles at dissection distance four

**Yusuke Saito** · 3 December 2026 · Research note, not peer reviewed  
[Illustrated paper (PDF)](paper/main.pdf) · [日本語解説](README.ja.md) · [Coordinate verification](verify.py)

**Exactly four pieces** are necessary and sufficient to turn the triangle with vertices $(0,0),(10,0),(0,1)$ into the triangle with vertices $(0,0),(20,-1),(30,-1)$. Both have area 5. In 2020, Nandakumar R. asked which prescribed minimum piece counts can be realized between two triangles of equal area. This example answers the case $n=4$. [Original question](https://mathoverflow.net/questions/350735/on-dissecting-a-triangle-into-another-triangle) · [Previous paper on three pieces](https://github.com/retortpasta/triangle-dissection-distance)

![Two triangles assembled from the same four numbered pieces. The physical coordinates are labeled, with both diagrams enlarged vertically by a factor of ten.](figures/dissection.png)

## Four pieces suffice

Make these three straight cuts in the source. All coordinates here are physical coordinates.

| Cut | Start | End |
|---|---|---|
| 1 | $(10,0)$ | $(0,1/3)$ |
| 2 | $(10,0)$ | $(0,1/2)$ |
| 3 | $(0,2/3)$ | $(5,1/2)$ |

Pieces 1 and 3 turn through 180 degrees about $(5,0)$ and $(10,0)$ respectively. Translate pieces 2 and 4 by $(10,-1)$ and $(20,-1)$ respectively. Each numbered piece ends up in the matching region on the right.

## Three pieces cannot suffice

If three pieces could form the target, three rigidly moved copies of the *whole* source could cover it. Each copy has diameter $\sqrt{101}<10.1$. The copies covering the two tips at $x=0$ and $x=30$ cannot reach the target band $10.1\le x\le19.9$. A third copy must cover that entire band.

Pick a point on the upper edge at each end of the band. Their horizontal separation is 9.8. Back in the source, their vertical separation is at most 1, so their horizontal separation is greater than 9.7. One of the two points must have come from the narrow tip, at $x>9.7$.

Take the width-one slice of the band next to that point, towards the other end. Every point in the slice is within $\sqrt2<1.5$ of the chosen point, so the whole slice must have come from the source cap $x>8.2$. The cap has area $81/500$, but the slice has area greater than $1/6$. Since $81/500<1/6$, such a cover is impossible. This also rules out three-piece dissections using reflections or irregular cuts.

## Reproduction

Run `python3 verify.py` with Python 3.10 or newer. It checks polygon intersections, congruences, areas and the two choices of width-one slice using exact rational arithmetic. The paper proves why these checks rule out all three-piece dissections. The figure can be regenerated with `python3 figures/make_figure.py` and Inkscape. To rebuild the paper with TikZ installed, run `pdflatex main.tex` twice in `paper/`. [LaTeX source](paper/main.tex)

The verification code is distributed under the [MIT License](LICENSE) and the paper and figure under [CC BY 4.0](LICENSE-docs).
