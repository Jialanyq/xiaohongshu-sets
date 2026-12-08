#!/usr/bin/env python3
"""Rosewood São Paulo 瑰丽圣保罗 小红书图组，日报第 42 期主推酒店（2026-12-08）：
17 张：01 封面 + 02 takeaway + 03-17 共 15 张干净图，全部 1080x1440 (3:4)，JPG quality 92。
格式沿用 Silo/Capella/Bisate/Post Ranch 新格式（2026-11-25 用户定）：封面 Ace v7 NaNarise 模板结构、
takeaway 第 2 张 v6 宋体大字压图、其余干净无字。
切入点（本店自己的）：“卖掉一部分，才能养活另一部分”——塔楼里 100 间 Private Rosewood Suites
只卖不租、整售、价格面议，是开发商的回款线；老医院留下来讲故事，新塔楼负责把十年的改造成本赚回来。
化用观点库 6.7 一条（遗产活化的商业模型可以是“长期租约养古建”——商业收入补贴养护，酒店得到造不出的场景）。
事实全部以 2026-12-08 日报 PART.1-4 与小红书文案.md 事实口径为准。
照片由子代理搜集（官网 19 张、Dezeen 9 张、其他资深媒体 13 张），见 src/manifest.md。

封面底图抉择（2026-12-08 实测）：
- rosewood-01/02 同一机位塔楼仰拍（02 为 3840px 大版），定 02。标准版式逐区核对：
  eyebrow 两区均匀亮蓝天（m~165/156，std 4-6），墨色字可读；拉丁名白字落在深色格栅塔楼上，
  逐字目检可读（“São”的 S 压到一条亮窗带上，仍可辨认）；钩子初版 y1200/1294 否决：
  “树，”与“医院”压到右下角亮绿香蕉叶上不可读。改用钩子 y1120/1214 并缩短两行
  （“楼上 250 棵树／楼下产科医院”），两行均完整落在左下深色塔楼基座区，逐字目检通过；
  钩子最后一行底边距 142px（≥60px，用户 2026-11-25 要求钩子往上放）。
- rosewood-06 屋顶泳池夜景否决作封面：拉丁名白字压到亮水面反光上（“Rosewood”中段被冲淡），
  拉丁名上移进夜空则第二行压到亮窗楼群上；改作 takeaway 底图。
- rosewood-01 与 02 为同一机位，02 像素更高（3840px），只用 02，01 不入选。
Takeaway 底图抉择（2026-12-08 实测）：
- rosewood-06 屋顶泳池夜景：顶部夜空区 (60,100,1000,380) 均值 77、std 21，三行白字宋体 48px
  逐字目检通过（顶部仅有两处细小天线亮点，不压字）。
干净图 15 张取舍：41 张候选中选用 17 张（含封面/takeaway）；未入选 24 张：
  rosewood-01（与 02 同一机位，02 像素更高）、rosewood-03（航拍城市全景，塔楼识别度弱于 24）、
  rosewood-04（塔楼阴云版，与 02 同机位重复）、rosewood-08（顶层无边泳池，与 07 同池重复）、
  rosewood-11（套房起居，与 10/12 内景重复）、rosewood-13/14（Expedia 套房内景，与 10/12 重复）、
  rosewood-20（水疗理疗室，与水晶屋 19 重复，留 1 张水疗）、rosewood-22（Dezeen 塔楼主图，与 02 同机位重复）、
  rosewood-23（塔楼格栅特写，局部重复）、rosewood-25（历史楼 Dezeen 版，与 05 同楼重复）、
  rosewood-26/28/29（Emerald 泳池，与 09 同池重复，留 1 张）、rosewood-32（Le Jardin Dezeen 版，与 16 同餐厅重复）、
  rosewood-33（Blaise 官网版，与 31 同餐厅重复）、rosewood-34（Bela Vista 酒吧，与 17 同类重复）、
  rosewood-35（庭院花园，与 18 入口夜景重复）、rosewood-36（大堂，与 18 重复）、
  rosewood-37（门廊书架，与 18 重复）、rosewood-38（水疗内景，与 19 重复）、
  rosewood-39（水疗休息区，与 19 重复）、rosewood-40（教堂音乐会，与 21 同教堂重复）。
"""
from PIL import Image, ImageDraw, ImageFont, ImageStat

SRC = "/home/hatch/workspace/xiaohongshu-rosewood-sao-paulo/src"
OUT = "/home/hatch/workspace/xiaohongshu-rosewood-sao-paulo"
W, H = 1080, 1440
INK = (26, 26, 26)
WHITE = (255, 255, 255)
SANS_B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SERIF_B = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
LATIN_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def latin(size):
    return ImageFont.truetype(LATIN_B, size)


def sans(size, bold=True):
    return ImageFont.truetype(SANS_B, size, index=2)


def serif(size, bold=True):
    return ImageFont.truetype(SERIF_B, size, index=2)


def crop_to(im, tw, th, focus_x=0.5, focus_y=0.5):
    w, h = im.size
    target = tw / th
    if w / h > target:
        nw = int(h * target)
        x0 = int(max(0, min(w - nw, focus_x * w - nw / 2)))
        box = (x0, 0, x0 + nw, h)
    else:
        nh = int(w / target)
        y0 = int(max(0, min(h - nh, focus_y * h - nh / 2)))
        box = (0, y0, w, y0 + nh)
    return im.crop(box).resize((tw, th), Image.LANCZOS)


def base(path, fx=0.5, fy=0.5):
    return crop_to(Image.open(path).convert("RGB"), W, H, fx, fy).convert("RGBA")


def tracked(d, x, y, s, size, fill, spacing=6):
    cx = x
    f = latin(size)
    for ch in s:
        d.text((cx, y), ch, font=f, fill=fill)
        cx += d.textlength(ch, font=f) + spacing
    return cx - spacing


def right_tracked(d, right, y, s, size, fill, spacing=6):
    f = latin(size)
    w = sum(d.textlength(c, font=f) + spacing for c in s) - spacing
    return tracked(d, right - w, y, s, size, fill, spacing)


def zone_stats(im, box):
    g = im.convert("L").crop(box)
    s = ImageStat.Stat(g)
    return f"mean {s.mean[0]:.0f} min {s.extrema[0][0]} max {s.extrema[0][1]} std {s.stddev[0]:.0f}"


def save(im, name):
    im.convert("RGB").save(f"{OUT}/{name}", quality=92)
    print("saved", name)


# ---- photo assignments ----
# COVER: Mata Atlantica tower, L'Artisien/Grand Luxury, 3840px.
COVER = (f"{SRC}/rosewood-02.jpg", 0.5, 0.5)
# TAKEAWAY: Belavista rooftop pool at night (TopView, Rodrigo Zorzi).
TAKEAWAY = (f"{SRC}/rosewood-06.jpg", 0.5, 0.5)
TAKEAWAY_LINES = [
    "最贵的房间不在房价表上——",
    "塔楼里 100 间可售的私人套房，",
    "卖掉一部分，才能养活另一部分。",
]
# CLEAN 03-17: (path, focus_x, focus_y, subject)
CLEAN = [
    (f"{SRC}/rosewood-24.jpg", 0.5, 0.5, "Aerial: Mata Atlantica tower joining the historic maternity building"),
    (f"{SRC}/rosewood-05.jpg", 0.5, 0.5, "Historic maternity building exterior, beige facade, green shutters"),
    (f"{SRC}/rosewood-07.jpg", 0.5, 0.5, "Penthouse terrace pool with panoramic city view from under the pergola"),
    (f"{SRC}/rosewood-09.jpg", 0.5, 0.5, "Emerald Garden pool with thatched-roof bar and tropical landscaping"),
    (f"{SRC}/rosewood-10.jpg", 0.5, 0.5, "Premier Suite bedroom, large bed, wood panelling, bow-and-arrow artwork"),
    (f"{SRC}/rosewood-12.jpg", 0.5, 0.5, "Two Bedroom Suite living area, white bed, wood panelling, city view"),
    (f"{SRC}/rosewood-30.jpg", 0.5, 0.5, "Matarazzo Suite in the landmark maternity building, city residence"),
    (f"{SRC}/rosewood-15.jpg", 0.5, 0.5, "Taraz restaurant dining room, South American cuisine, set for service"),
    (f"{SRC}/rosewood-16.jpg", 0.5, 0.5, "Le Jardin restaurant interior, dark wood panelling, warm ambient light"),
    (f"{SRC}/rosewood-31.jpg", 0.5, 0.5, "Blaise brasserie, chalet-like interior, green-glass stones in the walls"),
    (f"{SRC}/rosewood-17.jpg", 0.5, 0.5, "Rabo di Galo jazz bar decorative wall, dark wood, music-themed ornament"),
    (f"{SRC}/rosewood-19.jpg", 0.5, 0.5, "Asaya Spa Crystal Room, illuminated quartz points on mirrored shelves"),
    (f"{SRC}/rosewood-21.jpg", 0.5, 0.5, "Santa Luzia Chapel interior, ornate aisle with floral arrangements"),
    (f"{SRC}/rosewood-18.jpg", 0.5, 0.5, "Hotel entrance at night, warmly lit lobby blending indoor and outdoor"),
    (f"{SRC}/rosewood-41.jpg", 0.5, 0.5, "Hotel hallway with Brazilian art, common area"),
]


# ---------- 01. Cover: NaNarise template ----------
im = base(*COVER)
d = ImageDraw.Draw(im)
print("cover eyebrow L zone:", zone_stats(im, (60, 42, 480, 82)))
print("cover eyebrow R zone:", zone_stats(im, (600, 42, 1020, 82)))
tracked(d, 60, 42, "ROSEWOOD", 38, INK)
right_tracked(d, W - 60, 42, "SÃO PAULO · BRAZIL", 38, INK)
size = 150
d.text((60, 830), "Rosewood", font=latin(size), fill=WHITE)
w2 = d.textlength("São Paulo", font=latin(size))
d.text((W - 60 - w2, 990), "São Paulo", font=latin(size), fill=WHITE)
# huge Chinese hook, bottom-LEFT, WHITE 84px; lines shortened to stay on the dark
# tower base (banana leaves at bottom-right would wash out the tail characters).
# last line bottom margin 142px (>= 60px; user asked hooks higher, 2026-11-25).
hook = ["楼上 250 棵树", "楼下产科医院"]
hsize = 84
for i, line in enumerate(hook):
    d.text((60, 1120 + i * 94), line, font=sans(hsize), fill=WHITE)
print("cover hook zones:",
      zone_stats(im, (60, 1120, 700, 1204)),
      zone_stats(im, (60, 1214, 620, 1298)))
save(im, "rosewood-sao-paulo-01-封面.jpg")

# ---------- 02. Takeaway card (text directly on photo, NO panel) ----------
im = base(*TAKEAWAY).convert("RGBA")
d = ImageDraw.Draw(im)
size = 48
f = serif(size)
print("takeaway max width:", max(d.textlength(l, font=f) for l in TAKEAWAY_LINES))
print("takeaway zone:", zone_stats(im, (60, 100, 1000, 380)))
# White serif directly on the dark night sky: x60, y120/200/280.
for y, line in zip([120, 200, 280], TAKEAWAY_LINES):
    d.text((60, y), line, font=f, fill=WHITE)
save(im, "rosewood-sao-paulo-02-takeaway.jpg")

# ---------- 03-17. Clean photos ----------
for i, (path, fx, fy, _subject) in enumerate(CLEAN, start=3):
    save(base(path, fx, fy), f"rosewood-sao-paulo-{i:02d}.jpg")
