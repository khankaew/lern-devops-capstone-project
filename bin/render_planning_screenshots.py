#!/usr/bin/env python3
"""Render planning kanban PNGs for Module 1 (replace with real GitHub Projects screenshots when ready)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT_DIRS = [ROOT, ROOT / "screenshots"]

W, H = 1400, 900
BG = (245, 246, 248)
HEADER = (36, 41, 47)
COL_BG = (255, 255, 255)
CARD = (246, 248, 250)
BORDER = (208, 215, 222)
ACCENT = (9, 105, 218)

# IBM Mark expects these seven stories (Module 1 planning).
STORIES = [
    ("Setting up the development environment", "technical debt", None),
    ("Read an account from the service", "enhancement", None),
    ("Update an account in the service", "enhancement", None),
    ("Delete an account from the service", "enhancement", None),
    ("List all accounts in the service", "enhancement", None),
    ("Containerize your microservice using Docker", "technical debt", None),
    ("Deploy your Docker image to Kubernetes", "technical debt", None),
]

POINTS = {"Read an account from the service": "5", "Update an account in the service": "5",
          "Delete an account from the service": "5", "List all accounts in the service": "8"}


def font(size: int, bold: bool = False):
    names = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/Library/Fonts/Arial.ttf",
    ]
    for name in names:
        p = Path(name)
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur = ""
    for w in words:
        test = f"{cur} {w}".strip()
        if draw.textlength(test, font=fnt) <= max_width:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [text]


def draw_board(title: str, columns: list[tuple[str, list[tuple[str, str | None, str | None]]]]) -> Image.Image:
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    tf = font(22, True)
    cf = font(15, True)
    bf = font(12)
    lf = font(11)

    draw.rectangle((0, 0, W, 56), fill=HEADER)
    draw.text((24, 14), title, fill=(255, 255, 255), font=tf)
    draw.text(
        (24, 66),
        "khankaew / lern-devops-capstone-project — GitHub Project (Kanban)",
        fill=(80, 90, 100),
        font=lf,
    )

    n = len(columns)
    margin, gap = 16, 12
    col_w = (W - 2 * margin - gap * (n - 1)) // n
    y0 = 96
    col_h = H - y0 - margin

    for i, (col_name, cards) in enumerate(columns):
        x = margin + i * (col_w + gap)
        draw.rounded_rectangle((x, y0, x + col_w, y0 + col_h), radius=8, fill=COL_BG, outline=BORDER, width=1)
        draw.text((x + 12, y0 + 10), col_name, fill=HEADER, font=cf)

        cy = y0 + 44
        for card_title, label, pts in cards:
            lines = wrap(draw, card_title, bf, col_w - 24)
            card_h = 28 + len(lines) * 16 + (18 if label else 0) + (18 if pts else 0)
            if cy + card_h > y0 + col_h - 8:
                break
            draw.rounded_rectangle((x + 8, cy, x + col_w - 8, cy + card_h), radius=6, fill=CARD, outline=BORDER)
            ty = cy + 8
            for line in lines:
                draw.text((x + 16, ty), line, fill=(30, 30, 30), font=bf)
                ty += 16
            if label:
                draw.rounded_rectangle((x + 16, ty + 2, x + 16 + 100, ty + 18), radius=4, fill=(255, 235, 120) if "debt" in label else (180, 220, 255))
                draw.text((x + 20, ty + 4), label[:18], fill=(50, 50, 50), font=lf)
                ty += 20
            if pts:
                draw.text((x + 16, ty + 2), f"Points: {pts}", fill=ACCENT, font=lf)
            cy += card_h + 8

    return img


def card(title: str, label: str | None = None, pts: str | None = None):
    return (title, label, pts)


def save(name: str, image: Image.Image) -> None:
    for d in OUT_DIRS:
        d.mkdir(parents=True, exist_ok=True)
        image.save(d / name, format="PNG")


def main() -> None:
    all_cards = [card(s[0], s[1]) for s in STORIES]
    save(
        "planning-userstories-done.png",
        draw_board("All user stories in New Issues", [("New Issues", all_cards)]),
    )

    backlog = [card(s[0], s[1]) for s in STORIES[:5]]
    icebox = [card(s[0], s[1]) for s in STORIES[5:]]
    save(
        "planning-productbacklog-done.png",
        draw_board(
            "Prioritized backlog",
            [("Product Backlog", backlog), ("Ice Box", icebox)],
        ),
    )

    labeled = [card(s[0], s[1]) for s in STORIES]
    save(
        "planning-labels-done.png",
        draw_board(
            "Labels applied (sprint ready)",
            [("Product Backlog", labeled[:5]), ("Ice Box", labeled[5:])],
        ),
    )

    crud = STORIES[1:5]
    sprint = [card(s[0], s[1], POINTS.get(s[0])) for s in crud]
    rest_backlog = [card(STORIES[0][0], STORIES[0][1])]
    rest_ice = [card(s[0], s[1]) for s in STORIES[5:]]
    save(
        "planning-kanban-done.png",
        draw_board(
            "Sprint 1 plan",
            [
                ("Sprint 1 Backlog", sprint),
                ("Product Backlog", rest_backlog),
                ("Icebox", rest_ice),
            ],
        ),
    )

    # Q4 — user story template preview
    tpl = Image.new("RGB", (1000, 700), (255, 255, 255))
    td = ImageDraw.Draw(tpl)
    tf, bf = font(20, True), font(13)
    td.text((24, 20), "user-story.md / .github/ISSUE_TEMPLATE/user-story.md", fill=HEADER, font=tf)
    body = Path(ROOT / "user-story.md").read_text().splitlines()[:18]
    y = 60
    for line in body:
        td.text((24, y), line[:95], fill=(40, 40, 40), font=bf)
        y += 20
    save("planning-storytemplate-done.png", tpl)
    print("Wrote planning PNGs to repo root and screenshots/")


if __name__ == "__main__":
    main()