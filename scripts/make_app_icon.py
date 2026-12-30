#!/usr/bin/env python3
"""앱 아이콘: 길찾기 시리즈와 같은 열차 정면. 색과 앞 유리창만 이 나라 것.
남색 바탕에 빨간 열차(#C8102E). 유리창은 왕관: 국기 대신 영국을 떠올리게

  python3 scripts/make_app_icon.py

열차 모양은 일본길찾기 · KORA 와 같다. 모양을 고치면 시리즈 전부를 같이 고친다.
국기를 그대로 옮기지 않는다: 떠올리게만 한다.
"""
import math
import pathlib
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parents[1]
S = 4
N = 1024 * S
TOP = (6, 44, 128)
BOTTOM = (1, 25, 84)
WHITE = (255, 255, 255)
LAMP = WHITE
SIGN = WHITE
# 차체: 런던의 빨강
BODY = (200, 16, 46)
# 앞 유리창
WX, WY, WW, WH = 330, 304, 364, 216


def s(*v):
    return [round(x * S) for x in v]


def flag(d):
    """유리창 안 그림. 좌표는 유리창 왼쪽 위가 (0, 0), 크기 WW x WH."""
    navy, red = (1, 33, 105), (200, 16, 46)
    d.rectangle(s(0, 0, WW, WH), fill=WHITE)
    cx, cy = WW / 2, WH / 2 - 6
    # 왕관: 뾰족한 끝 셋과 아래 띠, 끝마다 빨간 구슬
    d.polygon(s(cx - 104, cy + 50, cx - 118, cy - 44, cx - 56, cy + 6, cx, cy - 72,
                cx + 56, cy + 6, cx + 118, cy - 44, cx + 104, cy + 50), fill=navy)
    d.rounded_rectangle(s(cx - 104, cy + 62, cx + 104, cy + 86), radius=8 * S, fill=navy)
    for x, y in ((cx - 118, cy - 50), (cx, cy - 78), (cx + 118, cy - 50)):
        d.ellipse(s(x - 15, y - 15, x + 15, y + 15), fill=red)


def main():
    img = Image.new("RGB", (N, N))
    d = ImageDraw.Draw(img)
    for y in range(N):
        t = y / (N - 1)
        d.line([(0, y), (N, y)], fill=tuple(round(a + (b - a) * t) for a, b in zip(TOP, BOTTOM)))
    d.rounded_rectangle(s(272, 176, 752, 760), radius=120 * S, fill=BODY)
    d.rounded_rectangle(s(402, 222, 622, 262), radius=20 * S, fill=SIGN)
    window = Image.new("RGB", (WW * S, WH * S))
    flag(ImageDraw.Draw(window))
    mask = Image.new("L", window.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, WW * S - 1, WH * S - 1], radius=48 * S, fill=255)
    img.paste(window, (WX * S, WY * S), mask)
    for cx in (392, 632):
        d.ellipse(s(cx - 38, 610, cx + 38, 686), fill=LAMP)
    for x0, x1 in ((392, 330), (632, 694)):
        d.line(s(x0, 740, x1, 852), fill=WHITE, width=44 * S)
        d.ellipse(s(x1 - 22, 830, x1 + 22, 874), fill=WHITE)
    d.rounded_rectangle(s(232, 852, 792, 892), radius=20 * S, fill=WHITE)
    out = ROOT / "UKTransit/Resources/Assets.xcassets/AppIcon.appiconset/AppIcon.png"
    img.resize((1024, 1024), Image.LANCZOS).save(out)
    print(out)


if __name__ == "__main__":
    main()
