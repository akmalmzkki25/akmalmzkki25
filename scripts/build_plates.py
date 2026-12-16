"""Render every static plate in both GitHub themes into assets/."""

from __future__ import annotations

import sys

import plates_figures
import plates_main

PLATES = {
    "hero": plates_main.hero,
    "work": plates_main.work,
    "route": plates_main.route,
    "fig-hope": plates_figures.hope,
    "fig-toba": plates_figures.toba,
    "fig-plankton": plates_figures.plankton,
    "fig-signify": plates_figures.signify,
}


def main(names: list[str]) -> None:
    for name in names or PLATES:
        for theme in ("light", "dark"):
            path = PLATES[name](theme).save(name)
            print(f"{path.name:28} {path.stat().st_size / 1024:6.1f} KB")


if __name__ == "__main__":
    main(sys.argv[1:])
