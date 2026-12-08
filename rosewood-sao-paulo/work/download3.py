#!/usr/bin/env python3
"""Round 3: Dezeen (static-2026 host) + official Picasso 2000px assets + spa/penthouse leads.
Keeps images with width >=1600 (any orientation); records size class for the manifest."""
import hashlib, io, os, json, urllib.request
from PIL import Image

SRC = "/home/hatch/workspace/xiaohongshu-rosewood-sao-paulo/src"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
      "Accept": "image/webp,image/jpeg,image/png,image/*;q=0.8",
      "Referer": "https://www.google.com/"}
DZ = "https://static-2026.dezeen.com/uploads/2024/11/"
PC = "https://picasso.rosewoodhotelgroup.com/transform/"

CANDS = [
 ("tower", "Jean Nouvel's Mata Atlantica Tower wrapped in wooden lattices (Dezeen hero, photography courtesy of Rosewood)",
  DZ+"rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_hero1.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("tower", "Close view of the Mata Atlantica Tower's wooden lattice facade with planting",
  DZ+"rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_2364_col_0.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("tower", "Aerial view of Rosewood São Paulo: tower joining the historic maternity building",
  DZ+"rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_2364_col_1.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("historic", "Restored Italianate maternity building housing the lobby, restaurants and guest rooms",
  DZ+"rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_2364_col_2.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("gardenpool", "Emerald Garden pool area with blue-green tiles and planting around the perimeter",
  DZ+"rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_2364_col_5.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("lobby", "Courtyard with lush gardens at Cidade Matarazzo",
  DZ+"rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_2364_col_10.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("lobby", "Lobby with wooden furniture, warm lighting and Brazilian design pieces",
  DZ+"rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_2364_col_15.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("lobby", "Porte cochere with seating and bookshelves at the hotel entrance",
  DZ+"rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_2364_col_16.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("restaurant", "Blaise brasserie, chalet-like interior with green-glass stones in the walls",
  DZ+"rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_2364_col_24.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("restaurant", "Le Jardin restaurant interior, the hotel's 24-hour grand café",
  DZ+"rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_2364_col_25.jpg",
  "Dezeen", "https://www.dezeen.com/2024/11/15/jean-nouvel-philippe-starck-rosewood-sao-paulo-hotel/", ""),
 ("gardenpool", "Emerald Pool hero image, rooftop garden oasis surrounded by lush greenery (official)",
  PC+"a00a8760-1117-4bee-999d-11e0df681cae/RWSPO_3-0_Brand-com_Assets_HERO_EmeraldPool",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/wellness", ""),
 ("spa", "Asaya Spa interior, bespoke wellness space with warm wood and soft light (official)",
  PC+"4461a7f2-f7a5-4f30-9566-890d5b6e12a0/RWSPO_3-0_Brand-com_Assets_Facilities_AsayaSpa_05",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/wellness", ""),
 ("spa", "Asaya Spa Crystal Room, hundreds of illuminated quartz points on mirrored shelves (official)",
  PC+"51bbaab5-e951-45b4-8bca-379698144a86/RWSPO_3-0_Brand-com_Assets_Wellness_AsayaSpa_CrystalRoom",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/wellness", ""),
 ("spa", "Asaya Spa private treatment room for solitary peace or shared moments (official)",
  PC+"c4ea445f-caac-4839-b0b2-2deebf5a1456/RWSPO_3-0_Brand-com_Assets_Wellness_AsayaSpa_PrivateRoom",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/wellness", ""),
 ("spa", "Asaya Spa lounge, crystal-lit resting area with a modern lounge chair (official)",
  PC+"2f33ddbc-4163-4bc5-b84c-a2e28af497a9/RWSPO_3-0_Brand-com_Assets_Wellness_AsayaSpa_Lounge",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/wellness", ""),
 ("bar", "Bela Vista Bar interior, signature cocktails and Mediterranean cuisine (official)",
  PC+"3d3dc1e2-e21a-47ea-81ce-c48036ea538c/RWSPO_3-0_Brand-com_Assets_Facilities_FB_BelaVista-1",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/dining", ""),
 ("restaurant", "Blaise restaurant, cozy booth with warm lighting (official)",
  PC+"5f45476b-b879-4570-9530-94659a0e22e2/RWSPO_3-0_Brand-com_Assets_Facilities_FB_Blaise-1",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/dining", ""),
 ("restaurant", "Le Jardin restaurant, illuminated table in the sophisticated grand café (official)",
  PC+"cbad6019-160a-4d49-979f-e7ec98ffbc03/RWSPO_3-0_Brand-com_Assets_Facilities_FB_LeJardin-1",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/dining", ""),
 ("room", "Matarazzo Suite hero image, city residence in the landmark maternity building (official)",
  PC+"7456ce2e-f51a-47fe-b0bc-da2f0f32bc55/RWSPO_3-0_Brand-com_Assets_HERO_Room_MatarazzoSuite",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/accommodation", ""),
 ("tower", "Mata Atlantica Tower exterior facade from the official facilities gallery (official)",
  PC+"d0526516-fbb7-4664-96ab-eb2c58f5dc7/RWSPO_3-0_Brand-com_Assets_Facilities_Exteriors-Facades_Tower",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/accommodation", ""),
 ("art", "Hotel hallway with Brazilian art, common area (official)",
  PC+"8e526c89-605a-4dd0-b80b-ba42ac195351/RWSPO_3-0_Brand-com_Assets_CommonArea_Hallway",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/gallery", ""),
 ("art", "Botanical-themed elevator with framed plant illustrations and specimens (official)",
  PC+"db057683-98c1-41f1-855f-99518c8f810d/RWSPO_3-0_Brand-com_Assets_DesignDetails_Elevator",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/gallery", ""),
 ("church", "Santa Luzia Chapel during a concert, ornate interior with warm light (official)",
  PC+"69991738-3e87-496d-9d6e-84885bf5a0f4/RWSPO_3-0_Brand-com_Assets_Experiences_ConcertodeSantaLuzia",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/gallery", ""),
 ("bar", "Rabo di Galo bar interior with live-music ambience (official)",
  PC+"d25266b6-fcc1-4cff-bd72-bf58da6d2982/RWSPO_3-0_Brand-com_Assets_Facilities_DesignDetails_RaboDiGalo-1",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/dining", ""),
 ("lobby", "Public spaces at Rosewood São Paulo, lobby seating spilling outdoors (official)",
  PC+"b0d0bf01-be50-4bce-873f-b0f057ce836d/RWSPO_Facilities_PublicSpaces",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/accommodation", ""),
 ("spa", "Asaya Spa Crystal Room, illuminated quartz crystals on mirrored shelves (Marcia Travessoni)",
  "https://marciatravessoni.com.br/wp-content/uploads/2024/03/Asaya-Spa-by-Guerlain-no-Rosewood-Sao-Paulo-.jpeg",
  "Marcia Travessoni", "https://marciatravessoni.com.br/lifestyle/guerlain-abre-primeiro-spa-no-brasil-com-servicos-a-partir-de-r-300/", ""),
 ("spa", "Asaya Spa Crystal Room, dense wall of illuminated rock crystals (Delporte Hospitality)",
  "https://delporte-hospitality.com/images/mag/anthony-ingham-le-luxe-qui-renonce-a-la-coherence/sp-crystal-room.jpg",
  "Delporte Hospitality", "https://delporte-hospitality.com/en/mag/anthony-ingham-the-luxury-that-gives-up-consistency", ""),
 ("spa", "Asaya Spa Crystal Room installation of illuminated quartz points (American Spa)",
  "https://qtxasset.com/quartz/qcloud2/media/image/Asaya%20Spa%20at%20Rosewood%20S%C3%A3o%20Paulo.png?VersionId=BRn58679Phpz2VZVQPduL2JxcE3jk6.7",
  "American Spa", "https://www.americanspa.com/spa-news/asaya-spa-rosewood-sao-paulo-debuts-crystal-room", ""),
 ("spa", "Asaya Spa crystal-lit lounge with modern lounge chair (Dia de Ajudar)",
  "https://media.diadeajudar.com.br/wp-content/uploads/2024/10/14235544/rosewood-_sp-asaya_-spa_0303-wide-large-3-2.jpg",
  "Dia de Ajudar", "https://diadeajudar.com.br/melhor-spa-em-sao-paulo-eleito-o-top-da-america-latina/", ""),
 ("room", "Penthouse suite living space with curved white sofa and staircase (Eu Quero Investir)",
  "https://portal.euqueroinvestir.com/wp-content/uploads/2025/09/Suite-do-Rosewood-Sao-Paulo-3.webp",
  "Eu Quero Investir", "https://euqueroinvestir.com/estiloelazer/suite-do-rosewood-sao-paulo-e-eleita-a-melhor-do-mundo", ""),
 ("room", "Penthouse suite bedroom with large bed and lush greenery backdrop (Eu Quero Investir)",
  "https://portal.euqueroinvestir.com/wp-content/uploads/2025/09/Suite-do-Rosewood-Sao-Paulo-4-1.webp",
  "Eu Quero Investir", "https://euqueroinvestir.com/estiloelazer/suite-do-rosewood-sao-paulo-e-eleita-a-melhor-do-mundo", ""),
]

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
        print(f"[{i:02d}] FAIL download {scene}: {str(e)[:90]} :: {url[:75]}")
        continue
    try:
        im = Image.open(io.BytesIO(data)); im.load()
    except Exception as e:
        print(f"[{i:02d}] FAIL not-image {scene}: {str(e)[:80]} :: {url[:75]}")
        continue
    w, h = im.size
    orient = "portrait" if h > w else ("square" if h == w else "landscape")
    strict = (w >= 1600) if orient != "landscape" else (w >= 2400)
    keep = w >= 1600
    print(f"[{i:02d}] {scene:10s} {im.format} {w}x{h} {orient:9s} {'STRICT' if strict else ('near  ' if keep else 'REJECT')} :: {url[:65]}")
    if not keep:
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
                        photog=photog, w=w, h=h, orient=orient, md5=md5,
                        strict=bool(strict), data=b))

print(f"\nKEPT {len(results)} new images")
n0 = len([f for f in os.listdir(SRC) if f.endswith(".jpg")])
for j, r in enumerate(results, 1):
    fn = f"rosewood-{n0+j:02d}.jpg"
    with open(os.path.join(SRC, fn), "wb") as f:
        f.write(r["data"])
    r["file"] = fn
    print(f"{fn}  {r['scene']:10s} {r['w']}x{r['h']} {'STRICT' if r['strict'] else 'near  '} md5={r['md5'][:10]} :: {r['theme'][:65]}")

p = os.path.join(SRC, "_results.json")
prev = json.load(open(p)) if os.path.exists(p) else []
for r in prev:
    if "strict" not in r:
        r["strict"] = (r["w"] >= 1600) if r["orient"] != "landscape" else (r["w"] >= 2400)
prev += [{k: v for k, v in r.items() if k != "data"} for r in results]
json.dump(prev, open(p, "w"), indent=2, ensure_ascii=False)
print("total in _results.json:", len(prev), "| strict:", sum(1 for r in prev if r["strict"]))
