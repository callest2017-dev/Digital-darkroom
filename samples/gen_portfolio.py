"""크몽 #896360 포트폴리오용 이미지 합성.

원본: 브라우저 캡처 4장(browser/cap-*.png, 723x945)
출력: work/landing-samples/portfolio/*.png
  - cover-1200.png        대표 이미지(1:1)
  - detail-01-salon.png   상세 1 (1200x1600)
  - detail-02-studio.png  상세 2 (1200x1600)
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).parent
OUT = ROOT / "portfolio"
OUT.mkdir(exist_ok=True)

F_SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
F_SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.otf"

INK = (34, 28, 23)
SOFT = (110, 98, 84)
ACC = (176, 82, 47)
PAPER = (247, 242, 232)


def font(path, size):
    return ImageFont.truetype(path, size)


def tracked(draw, xy, text, fnt, fill, tracking=0, anchor_left=True):
    """letter-spaced text; returns width"""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x - xy[0] - tracking


def text_w(draw, text, fnt, tracking=0):
    return sum(draw.textlength(c, font=fnt) + tracking for c in text) - tracking


def bg(w, h, top=(250, 246, 238), bottom=(240, 231, 217)):
    im = Image.new("RGB", (w, h), top)
    d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / h
        c = tuple(round(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (w, y)], fill=c)
    # soft vignette
    v = Image.new("L", (w, h), 0)
    dv = ImageDraw.Draw(v)
    dv.ellipse([-w * .3, -h * .35, w * 1.3, h * 1.15], fill=26)
    v = v.filter(ImageFilter.GaussianBlur(220))
    im = Image.composite(Image.new("RGB", (w, h), (255, 252, 246)), im, v)
    return im


def card(src, w, h, radius=26, border=8, border_col=(255, 255, 255), shadow=True):
    """rounded screen card from a capture"""
    shot = Image.open(src).convert("RGB")
    # fill to aspect
    tw, th = w - 2 * border, h - 2 * border
    sw, sh = shot.size
    scale = max(tw / sw, th / sh)
    shot = shot.resize((round(sw * scale), round(sh * scale)), Image.LANCZOS)
    left = (shot.width - tw) // 2
    top = (shot.height - th) // 2
    shot = shot.crop((left, top, left + tw, top + th))

    inner = Image.new("RGB", (tw, th), (255, 255, 255))
    mask = Image.new("L", (tw, th), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, tw - 1, th - 1], radius=radius - border, fill=255)
    inner.paste(shot, (0, 0), mask)

    frame = Image.new("RGB", (w, h), border_col)
    fmask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(fmask).rounded_rectangle([0, 0, w - 1, h - 1], radius=radius, fill=255)
    frame.paste(inner, (border, border))

    if shadow:
        sh_img = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0))
        ImageDraw.Draw(sh_img).rounded_rectangle([40, 46, w + 40, h + 46], radius=radius, fill=(70, 55, 35, 70))
        sh_img = sh_img.filter(ImageFilter.GaussianBlur(22))
        base = Image.new("RGBA", (w + 80, h + 80), (0, 0, 0, 0))
        base.alpha_composite(sh_img)
        base.paste(frame, (40, 40), fmask)
        return base, (40, 40)
    return frame, (0, 0)


def compose(canvas, piece, pos):
    shadowed, (ox, oy) = piece
    canvas.alpha_composite(shadowed, (pos[0] - ox, pos[1] - oy))


def cover():
    W = H = 1200
    im = bg(W, H).convert("RGBA")
    d = ImageDraw.Draw(im)

    tracked(d, (90, 96), "LANDING PAGE", font(F_SANS, 22), ACC, 6)
    d.text((88, 138), "모바일 한 장 랜딩페이지", font=font(F_SERIF, 62), fill=INK, stroke_width=1, stroke_fill=INK)
    d.text((90, 232), "실제로 동작하는 샘플 2종", font=font(F_SANS, 30), fill=SOFT)

    w, h = 430, 562
    compose(im, card(str(ROOT.parent.parent / "browser" / SALON_TOP), w, h), (105, 330))
    compose(im, card(str(ROOT.parent.parent / "browser" / STUDIO_TOP), w, h), (665, 330))

    d = ImageDraw.Draw(im)
    d.text((105, 930), "01  예약형 뷰티·케어샵", font=font(F_SANS, 26), fill=INK)
    d.text((105, 968), "메뉴·가격·후기 + 온라인 예약 시트", font=font(F_SANS, 19), fill=SOFT)
    d.text((665, 930), "02  1인 브랜드·서비스 소개", font=font(F_SANS, 26), fill=INK)
    d.text((665, 968), "갤러리·진행 방식·패키지·문의 폼", font=font(F_SANS, 19), fill=SOFT)

    d.line([(90, 1052), (1110, 1052)], fill=(214, 203, 186), width=2)
    d.text((90, 1082), "크몽 · 모바일에 잘 보이는 한 장짜리 홈페이지 / 랜딩페이지 제작", font=font(F_SANS, 21), fill=SOFT)
    im.convert("RGB").save(OUT / "cover-1200.png", quality=92)


def detail(fname, label, title, sub, shots, bullets, tone):
    W, H = 1200, 1600
    im = bg(W, H, *tone).convert("RGBA")
    d = ImageDraw.Draw(im)
    tracked(d, (90, 92), label, font(F_SANS, 21), ACC, 6)
    d.text((88, 130), title, font=font(F_SERIF, 56), fill=INK, stroke_width=1, stroke_fill=INK)
    d.text((90, 210), sub, font=font(F_SANS, 26), fill=SOFT)

    w, h = 470, 614
    compose(im, card(str(ROOT.parent.parent / "browser" / shots[0][0]), w, h), (90, 300))
    compose(im, card(str(ROOT.parent.parent / "browser" / shots[1][0]), w, h), (640, 300))

    d = ImageDraw.Draw(im)
    d.text((92, 948), shots[0][1], font=font(F_SANS, 21), fill=SOFT)
    d.text((642, 948), shots[1][1], font=font(F_SANS, 21), fill=SOFT)

    y = 1035
    for head, body in bullets:
        d.ellipse([92, y + 12, 104, y + 24], fill=ACC)
        d.text((124, y), head, font=font(F_SANS, 30), fill=INK)
        d.text((124, y + 40), body, font=font(F_SANS, 22), fill=SOFT)
        y += 118

    d.line([(90, 1494), (1110, 1494)], fill=(214, 203, 186), width=2)
    d.text((90, 1520), "샘플 페이지 · 실제 매장/브랜드가 아닌 예시입니다", font=font(F_SANS, 20), fill=(140, 128, 112))
    im.convert("RGB").save(OUT / fname, quality=92)
    print(fname)


SALON_TOP = "cap-salon-top-2026-12-07-164349.png"
STUDIO_TOP = "cap-studio-top-2026-12-07-164320.png"
SALON_MENU = "cap-salon-menu4-2026-12-07-164638.png"
STUDIO_PKG = "cap-studio-package-2026-12-07-164414.png"

if __name__ == "__main__":
    cover()
    detail(
        "detail-01-salon.png", "SAMPLE 01",
        "예약형 뷰티·케어샵",
        "첫 화면에서 예약까지 3번의 탭",
        [(SALON_TOP, "첫 화면 · 히어로와 예약 CTA"), (SALON_MENU, "시술 메뉴와 가격표")],
        [
            ("온라인 예약 시트", "시술 선택 → 날짜·시간 → 이름·연락처. 별도 앱 없이 페이지 안에서 접수"),
            ("가격·메뉴를 한눈에", "시술별 금액과 설명을 접었다 펼 수 있게. 전화 문의를 줄이는 구성"),
            ("후기와 위치", "실제 후기 톤으로 신뢰를 만들고, 지도·영업시간·주차를 마지막에 배치"),
        ],
        ((251, 247, 240), (243, 234, 221)),
    )
    detail(
        "detail-02-studio.png", "SAMPLE 02",
        "1인 브랜드 소개",
        "사진가 한 명의 브랜드를 한 장에",
        [(STUDIO_TOP, "첫 화면 · 필름 무드의 히어로"), (STUDIO_PKG, "패키지 가격과 MOST 강조")],
        [
            ("작업 갤러리", "필름별 캡션과 함께 3장 배치. 사진이 주인공이 되도록 여백을 크게"),
            ("진행 방식 3단계", "문의 전 불안을 줄이는 절차 안내. 카톡 문의를 줄이는 효과"),
            ("패키지와 문의 폼", "가격을 먼저 보여주고, 희망 날짜를 받는 문의 시트로 연결"),
        ],
        ((246, 243, 234), (238, 232, 219)),
    )
