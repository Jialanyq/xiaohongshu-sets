#!/usr/bin/env python3
"""Round 2: download more Rosewood Sao Paulo candidates, verify with PIL, save JPG q92."""
import hashlib, io, os, json, urllib.request
from PIL import Image

SRC = "/home/hatch/workspace/xiaohongshu-rosewood-sao-paulo/src"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
      "Accept": "image/webp,image/jpeg,image/png,image/*;q=0.8",
      "Referer": "https://www.google.com/"}

CANDS = [
 ("tower", "Jean Nouvel's Mata Atlantica Tower wrapped in wooden lattices (Dezeen hero, photography courtesy of Rosewood)",
  "https://static.dezeen.com/uploads/2024/11/rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_hero1.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("tower", "Aerial view of Rosewood São Paulo: Mata Atlantica Tower joining the historic maternity building",
  "https://static.dezeen.com/uploads/2024/11/rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_2364_col_1.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("historic", "Restored Italianate maternity building housing the lobby, restaurants and guest rooms",
  "https://static.dezeen.com/uploads/2024/11/rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_2364_col_2.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("gardenpool", "Courtyard with lush gardens at Cidade Matarazzo",
  "https://static.dezeen.com/uploads/2024/11/rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_2364_col_10.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("gardenpool", "Emerald Garden pool area with blue-green tiles and planting around the perimeter",
  "https://static.dezeen.com/uploads/2024/11/rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_2364_col_5.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("lobby", "Porte cochere with seating and bookshelves at the hotel entrance",
  "https://static.dezeen.com/uploads/2024/11/rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_2364_col_16.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("lobby", "Lobby with wooden furniture, warm lighting and Brazilian design pieces",
  "https://static.dezeen.com/uploads/2024/11/rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_2364_col_15.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("restaurant", "Le Jardin restaurant interior, the hotel's 24-hour grand café",
  "https://static.dezeen.com/uploads/2024/11/rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_2364_col_25.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("restaurant", "Blaise brasserie, chalet-like interior with green-glass stones in the walls",
  "https://static.dezeen.com/uploads/2024/11/rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_2364_col_24.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("tower", "Mata Atlantica Tower under a clear blue sky, terraced jungle facade (L'Artisien / Grand Luxury)",
  "https://res.cloudinary.com/grand-luxury/image/upload/w_1280,h_700,q_50,f_auto,c_fill,g_center,dpr_3/remote_glh/original/115051-root-exteriors-front-facade.jpg",
  "L'Artisien (Grand Luxury Hotels)", "https://www.lartisien.com/hotel/rosewood-sao-paulo", ""),
 ("tower", "Mata Atlantica Tower with extensive greenery against the sprawling city skyline",
  "https://wayfarer.com.br/wp-content/uploads/2025/10/RWSPO-Tower-Image_4.jpg",
  "Wayfarer", "https://wayfarer.com.br/belmond-copacabana-palace-e-rosewood-sao-paulo-entre-os-melhores-do-mundo-segundo-o-the-worlds-50-best-hotels/", ""),
 ("gardenpool", "Rosewood São Paulo pool surrounded by tropical planting (Wayfarer)",
  "https://wayfarer.com.br/wp-content/uploads/2025/10/Rosewood-Sao-Paulo-pool.jpg",
  "Wayfarer", "https://wayfarer.com.br/belmond-copacabana-palace-e-rosewood-sao-paulo-entre-os-melhores-do-mundo-segundo-o-the-worlds-50-best-hotels/", ""),
 ("tower", "Modern tower rising behind the historic low-rise building, daytime architectural photograph",
  "https://b3998794.smushcdn.com/3998794/wp-content/uploads/2025/11/Rosewood-Sao-Paulo-1_W50BH25-profile.jpg?lossy=2&strip=1&webp=1",
  "You Are Travel (The World's 50 Best Hotels profile)", "https://youare.travel/the-worlds-50-best-drops-best-hotels-list-1-50-who-made-the-list/", ""),
 ("restaurant", "Warmly lit restaurant interior with dark wood, hanging greenery and patterned flooring (50 Best discovery)",
  "https://www.theworlds50best.com/discovery/filestore/jpg/Rosewood%20Sao%20Paulo%20-interior.jpg",
  "The World's 50 Best Hotels", "https://www.theworlds50best.com/", ""),
 ("tower", "Aerial view of the dense cityscape with the classical historic building prominent (Bloomberg Línea)",
  "https://www.bloomberglinea.com/resizer/v2/HIK6ETZIVRFFHI4RV3EZGCCGMQ.jpg?auth=d510905e48a7f5c0d2cb4eb3c15f2458d1756060920fba0c97618f16910e41d3&width=2400&height=1260&quality=80&smart=true",
  "Bloomberg Línea", "https://www.bloomberglinea.com/english/what-are-the-latin-american-hotels-among-the-top-50-in-the-world/?outputType=amp", ""),
 ("tower", "Mata Atlantica tower with dramatic stormy sky, Brazilian flag on the roof garden",
  "https://s3.eu-central-3.ionoscloud.com/redfaz/reddit/images/efc18c7eca8f706cbd2baa7b0af1df21d955fc5ad2be49a06ba64503bd0a08ec.jpg",
  "Redfaz (Reddit mirror)", "https://www.redfaz.com/c/off-topic/hotel-rosewood-en-sao-paulo", ""),
 ("room", "Two Bedroom Suite living area with white bed, wood panelling and city view (official, large preset)",
  "https://images.rosewoodhotels.com/is/image/rwhg/RWSPO_Accommodations_TwoBedroomSuite%20(1):WIDE-LARGE-16-9",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/pt/sao-paulo/accommodation/suites/two-bedroom-suite", ""),
 ("church", "Santa Luzia Chapel interior, ornate aisle with floral arrangements leading to the altar (official, large preset)",
  "https://images.rosewoodhotels.com/is/image/rwhg/RWSPO_MeetingsandEvents_SantaLuziaChapel_NewHeaderImage:WIDE-LARGE-16-9",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/events/event-space-listing/santa-luzia-chapel", ""),
 ("rooftop", "Penthouse terrace pool with panoramic city view from under the pergola (official, large preset)",
  "https://images.rosewoodhotels.com/is/image/rwhg/RWSPO_Accomodations_Penthouse%20(4)-1:WIDE-LARGE-16-9",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/pt/sao-paulo/accommodation/rosewood-the-suites/penthouse", ""),
 ("rooftop", "Penthouse infinity pool framed by tropical foliage and a wooden pergola (official, large preset)",
  "https://images.rosewoodhotels.com/is/image/rwhg/RWSPO_Accomodations_Penthouse%20(6):WIDE-LARGE-16-9",
  "Rosewood Hotels (official)", "https://rosewoodhotels.com/pt/sao-paulo/accommodation", ""),
 ("restaurant", "Le Jardin restaurant interior, dark wood panelling and warm ambient lighting (official, large preset)",
  "https://images.rosewoodhotels.com/is/image/rwhg/RWSPO_RestaurantsAndBars_LeJardin:WIDE-LARGE-16-9",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/dining/le-jardin", ""),
 ("room", "Expedia gallery: suite bedroom with city view (requested at 2400px)",
  "https://images.trvl-media.com/lodging/71000000/70400000/70393500/70393469/147b851e.jpg?impolicy=fcrop&w=2400&h=1600",
  "Expedia", "https://www.expedia.co.kr/en/Sao-Paulo-Hotels-Rosewood-Sao-Paulo.h70393469.Hotel-Information", ""),
 ("room", "Expedia gallery: suite bedroom and lounge area (requested at 2400px)",
  "https://images.trvl-media.com/lodging/71000000/70400000/70393500/70393469/6a41a681.jpg?impolicy=fcrop&w=2400&h=1600",
  "Expedia", "https://www.expedia.co.kr/en/Sao-Paulo-Hotels-Rosewood-Sao-Paulo.h70393469.Hotel-Information", ""),
 ("historic", "Historic building with modern rooftop addition under a bright blue sky (Trip.com)",
  "https://ak-d.tripcdn.com/images/0226a12000b2gbe812C5E_R_1200_800_R5_D.jpg_.webp",
  "Trip.com", "https://www.trip.com/hotels/sao-paulo-hotel-detail-73129001/rosewood-sao-paulo/", ""),
]

# existing md5s
existing = {}
for fn in os.listdir(SRC):
    if fn.endswith(".jpg"):
        with open(os.path.join(SRC, fn), "rb") as f:
            existing[hashlib.md5(f.read()).hexdigest()] = fn

def fetch(url, referer=None):
    h = dict(UA)
    if referer:
        h["Referer"] = referer
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

results = []
for i, (scene, theme, url, src_name, page, photog) in enumerate(CANDS, 1):
    try:
        data = fetch(url)
    except Exception as e:
        print(f"[{i:02d}] FAIL download {scene}: {str(e)[:90]} :: {url[:80]}")
        continue
    try:
        im = Image.open(io.BytesIO(data)); im.load()
    except Exception as e:
        print(f"[{i:02d}] FAIL not-image {scene}: {str(e)[:80]} :: {url[:80]}")
        continue
    w, h = im.size
    orient = "portrait" if h > w else ("square" if h == w else "landscape")
    ok = (w >= 1600) if orient != "landscape" else (w >= 2400)
    print(f"[{i:02d}] {scene:10s} {im.format} {w}x{h} {orient:9s} {'OK ' if ok else 'REJECT size'} :: {url[:70]}")
    if not ok:
        continue
    if im.mode != "RGB":
        im = im.convert("RGB")
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=92)
    b = buf.getvalue()
    md5 = hashlib.md5(b).hexdigest()
    if md5 in existing:
        print(f"[{i:02d}] DUP of {existing[md5]}")
        continue
    existing[md5] = "new"
    results.append(dict(scene=scene, theme=theme, url=url, src=src_name, page=page,
                        photog=photog, w=w, h=h, orient=orient, md5=md5, data=b))

print(f"\nKEPT {len(results)} new images")
n0 = len([f for f in os.listdir(SRC) if f.endswith(".jpg")])
for j, r in enumerate(results, 1):
    fn = f"rosewood-{n0+j:02d}.jpg"
    with open(os.path.join(SRC, fn), "wb") as f:
        f.write(r["data"])
    r["file"] = fn
    print(f"{fn}  {r['scene']:10s} {r['w']}x{r['h']} {r['orient']:9s} md5={r['md5'][:10]} :: {r['theme'][:70]}")

prev = []
p = os.path.join(SRC, "_results.json")
if os.path.exists(p):
    prev = json.load(open(p))
prev += [{k: v for k, v in r.items() if k != "data"} for r in results]
json.dump(prev, open(p, "w"), indent=2, ensure_ascii=False)
print("total in _results.json:", len(prev))
