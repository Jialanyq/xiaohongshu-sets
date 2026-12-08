#!/usr/bin/env python3
"""Download Rosewood Sao Paulo candidate photos, verify with PIL, save as JPG q92."""
import hashlib, io, os, sys, urllib.request, urllib.error
from PIL import Image

SRC = "/home/hatch/workspace/xiaohongshu-rosewood-sao-paulo/src"
os.makedirs(SRC, exist_ok=True)

# (scene, theme_en, url, source_name, source_page, photographer)
CANDS = [
 ("tower", "Jean Nouvel's Mata Atlantica vertical-forest tower seen from street level, lush terraces against blue sky",
  "https://blog.panrotas.com.br/hotel-inspectors/wp-content/uploads/sites/20/2026/04/Rosewood-Sao-Paulo714d4f99-dc11-4474-8867-5fd2e825fcfc.jpg",
  "Panrotas / Hotel Inspectors", "https://blog.panrotas.com.br/hotel-inspectors/2026/04/03/review-rosewood-sao-paulo/", ""),
 ("tower", "Mata Atlantica tower with rust-coloured lattice screens and cascading greenery under a dramatic sky",
  "https://smartflyer-cdn.s3.amazonaws.com/wp-content/uploads/20260505164214/rosewood-sao-paulo-hero-scaled.webp",
  "SmartFlyer", "https://smartflyer.com/review/rosewood-sao-paulo/", ""),
 ("tower", "Mata Atlantica tower low-angle view with banana leaves in the foreground and the historic building beside it",
  "https://img-spur.hpplus.jp/article/parts/image/34/34cccbd9-c312-4f7e-b778-450aa68fa46a-3213x3213.jpg",
  "SPUR (Shueisha)", "https://spur.hpplus.jp/lifestyle/hitrip/2025-06-19-hE7Y9Q/", ""),
 ("tower", "Mata Atlantica tower in the dense Sao Paulo skyline, biophilic facade with rooftop pergola",
  "https://rasktravel.com/wp-content/uploads/sites/56688/2026/08/Rosewood-Sao-Paolo.jpg",
  "Rask Travel", "https://rasktravel.com/whats-next-for-rosewood-hotels-the-new-openings-were-watching/", ""),
 ("tower", "Torre Mata Atlantica facade detail: wooden louvres and vines cascading down the tower",
  "https://img4.boatcdn.com/review_img/1ce963722948ee8da8534aac3d99d936",
  "WanderBoat", "https://wanderboat.ai/hotels/brazil/regi%C3%A3o-imediata-de-s%C3%A3o-paulo/torre-mata-atl%C3%A2ntica---rosewood/GED1HLK2QWOknXwt6IqeZA", ""),
 ("tower", "Mata Atlantica tower with tropical planting in the foreground, clear blue sky",
  "https://revistahoteis.com.br/wp-content/uploads/2025/10/Hotel-Rosewood-Sao-Paulo.jpg",
  "Revista Hotéis", "https://revistahoteis.com.br/rosewood-sao-paulo-conquista-posicao-importante-em-premiacao/", ""),
 ("tower", "Mata Atlantica tower rising above the city, green terraces and metal framework crown",
  "https://www.designspeak.asia/wp-content/uploads/2024/12/rosewood-sao-paulo_jean-nouvel_philippe-starck_dezeen_hero1-e1734051197601.jpg",
  "DesignSpeak Asia (Dezeen image)", "https://www.designspeak.asia/jean-nouvel-designs-vertical-garden-tower-for-rosewood-sao-paulo-hotel/", ""),
 ("tower", "Mata Atlantica tower low-angle view with black metal railing in the foreground",
  "https://caratsandcake.com/_images/webcache3/rosewood-sao-paulo-01_-_abcdef_-_09757f397fbb1b3b2919c155949acec4c7f969e0.webp",
  "Carats & Cake", "https://caratsandcake.com/venue/rosewood-sao-paulo", ""),
 ("historic", "Historic maternity hospital building (Maternidade Condessa Filomena Matarazzo) facade with green shutters",
  "https://www.avantto.com.br/wp-content/uploads/2022/04/RWSPO_Maternity-cortada.jpg",
  "Avantto", "https://www.avantto.com.br/blog/experiencias/hotel-rosewood-sao-paulo/", ""),
 ("historic", "Historic building facade with the modern tower rising behind it, daytime exterior",
  "https://www.americanexpress.com/de-de/amexcited/dam/asset/serve/id/5533/rosewood-hotel-sao-paulo_titel_facade-scaled.jpg?v=1779890295",
  "American Express (DE)", "https://www.americanexpress.com/de-de/amexcited/benefits/hotel/rosewood-hotel-sao-paulo-553", ""),
 ("historic", "Historic beige mansion with arched windows and green shutters, daytime exterior",
  "https://d11vyokdyewbcr.cloudfront.net/2927427_xlarge_980b4588.jpg",
  "A Small World", "https://www.asmallworld.com/collection/special_offers/rosewood-sao-paulo", ""),
 ("historic", "Historic building and tower together in a tour-operator hero image",
  "https://assets.travel-media.co/image/upload/c_fill/g_auto/w_1200/dpr_auto/f_auto/q_auto:best/e_sharpen:50/w_3840/kt/live/pictures/latin-america/brazil-argentina-chile/brazil/sao-paulo/hotel/rosewood-sao-paulo/rosewood-sao-paulo-brazil-tours",
  "Kensington Tours", "https://az.kensingtontours.com/tours/latin-america/brazil/a-gastronomic-journey-of-brazil", ""),
 ("rooftop", "Belavista Rooftop infinity pool at dusk overlooking the Sao Paulo skyline (Galerie Magazine)",
  "https://cdn.galeriemagazine.com/wp-content/uploads/2025/04/74A2354_WEB-2400x1568.jpg?strip=all&quality=92",
  "Galerie Magazine", "https://galeriemagazine.com/hotel-of-the-week-rosewood-sao-paulo/", ""),
 ("rooftop", "Belavista Rooftop pool deck with patterned tiles, lattice screens and city view in daylight",
  "https://travellermade.com/wp-content/uploads/2012/07/Background_RWSPO_Dining_RooftopPool.jpg",
  "Traveller Made", "https://travellermade.com/hotel-partners-central-south-america/rosewood-sao-paulo-brazil/", ""),
 ("rooftop", "Penthouse rooftop infinity pool with submerged loungers, tropical planting and pergola shadows",
  "https://picasso.rosewoodhotelgroup.com/transform/c9a7976a-debd-48cf-858a-012423e6d6a0/RWSPO_3-0_Brand-com_Assets_Accomodations_Penthouse-6",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/residences/ownership/sao-paulo", ""),
 ("rooftop", "Penthouse pool at dusk with the city skyline beyond, view from under the pergola",
  "https://secure.s.forbestravelguide.com/img/properties/rosewood-sao-paulo/rosewood-sao-paolo-penthouse-pool.jpg",
  "Forbes Travel Guide", "https://www.ForbesTravelGuide.com/hotels/sao-paulo-brazil/rosewood-sao-paulo", ""),
 ("rooftop", "Bela Vista rooftop bar and pool at twilight, curved water feature over turquoise water",
  "https://topview.com.br/wp-content/uploads/2025/03/Bela-Vista_RWSPO_Creditos-Rodrigo-Zorzi-2-scaled.jpg",
  "TopView", "https://topview.com.br/estilo/gastronomia/drinks-autorais-e-culinaria-mediterranea-com-vista-deslumbrante-de-sao-paulo/", "Rodrigo Zorzi"),
 ("rooftop", "Rooftop infinity pool with loungers and banana leaves along the vine-covered wall",
  "https://ondesdelimmo.com/images/actualites/art-de-vivre/decouvrir/Rosewood-Sao-Paulo-7.jpg",
  "Ondes de l'Immo", "https://ondesdelimmo.com/push/rosewood-sao-paulo-la-nouvelle-vision-du-luxe-urbain-classee-parmi-les-meilleurs-hotels-damerique-du-sud", ""),
 ("rooftop", "Penthouse rooftop pool at dusk, pool edge against the dense city skyline",
  "https://www.dotwnews.com/uploads/posts_photos/large-rwspo_accomodations_penthouse_(26)-0d123ae3-a9aa-4f6e-95a470b7656f1503-2-7wzwwe.jpg",
  "DOTW News", "https://www.dotwnews.com/resorts/8-luxury-latin-american-properties-you-must-visit", ""),
 ("rooftop", "Penthouse terrace pool framed by lush foliage and a wooden pergola under a bright sky",
  "https://images.rosewoodhotels.com/is/image/rwhg/RWSPO_Accomodations_Penthouse%20(6):WIDE-MEDIUM-4-3",
  "Rosewood Hotels (official)", "https://rosewoodhotels.com/pt/sao-paulo/accommodation", ""),
 ("rooftop", "Panoramic city view from the penthouse terrace with the pool in the foreground",
  "https://picasso.rosewoodhotelgroup.com/transform/0d123ae3-a9aa-4f6e-95a4-70b7656f1503/RWSPO_Accomodations_Penthouse-26",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/about/timeline", ""),
 ("gardenpool", "Emerald Garden pool winding through a lush tropical courtyard between the historic buildings",
  "https://www.maladeaventuras.com/wp-content/uploads/2022/07/rosewood-sao-paulo-hoteis-romanticos-sp.jpg",
  "Mala de Aventuras", "https://www.maladeaventuras.com/hoteis-romanticos-em-sao-paulo/", ""),
 ("gardenpool", "Emerald Garden pool from above, irregular turquoise pool surrounded by dense tropical planting",
  "https://ecrie70.com.br/sistema/conteudos/imagem/g_66_0_1_18092024163440.jpg",
  "Robb Report Brasil", "http://robbreportbrasil.com.br/robb-report-brasil/noticias/viagem-e-turismo/pelo-segundo-ano-consecutivo-rosewood-sao-paulo-e-eleito-o-melhor-hotel-da-america-do-sul-pelo-the-worlds-50-best-hotels-2024", ""),
 ("gardenpool", "Garden-level pool with curved edge, lounge chairs and tropical landscaping (Asaya Spa / Guerlain)",
  "https://www.guerlain.com/on/demandware.static/-/Library-Sites-Guerlain_SharedLibrary/default/dw7aad2e83/spa/SDP/AMERIQUE/BRAZIL/SAO%20PAULO/SPAS_SAO-PAULO_CARROUSEL-IMG_PDP_DESKTOP_07.jpg",
  "Guerlain (Asaya Spa)", "https://www.guerlain.com/ru/ru/c/guerlain-spa-rosewood-sao-paulo.html", ""),
 ("gardenpool", "Sunlit outdoor garden pool with turquoise tiles and tropical planting",
  "https://www.uniqhotels.com/media/cache/6a/e0/6ae02b379b0271f1dadb592cf2162406.jpg",
  "Uniq Hotels", "https://www.uniqhotels.com/rosewood-sao-paulo/", ""),
 ("room", "Premier Suite bedroom with large bed, wood panelling and a bold bow-and-arrow artwork",
  "https://images.rosewoodhotels.com/is/image/rwhg/RWSPO_Accomodations_PremierSuiteBedroom:WIDE-LARGE-16-9",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/pt/sao-paulo/accommodation/suites/premier-suite", ""),
 ("room", "Two Bedroom Suite living area with white bed, wood panelling and city view through large windows",
  "https://images.rosewoodhotels.com/is/image/rwhg/RWSPO_Accommodations_TwoBedroomSuite%20(1):WIDE-MEDIUM-4-3",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/pt/sao-paulo/accommodation/suites/two-bedroom-suite", ""),
 ("room", "Guestroom interior with warm wood, stone fireplace and modern furniture (Sleeper Magazine)",
  "https://www.sleepermagazine.com/wp-content/uploads/2022/01/rw-sao-3.jpg",
  "Sleeper Magazine", "https://www.sleepermagazine.com/stories/projects/rosewood-sao-paulo-opens-its-doors/", ""),
 ("room", "Suite living space with guitar-shaped wall decor, sofa and large bed",
  "https://elitevoyage.com/wp-content/uploads/2023/01/Rosewood-Sao-Paolo-comp-4-scaled.jpg",
  "EliteVoyage", "https://elitevoyage.com/lodging/rosewood-sao-paulo/", ""),
 ("room", "Junior suite bedroom with beige sofa, wood panelling and large windows",
  "https://latinluxurystays.com/wp-content/uploads/2026/09/rosewood-sao-paulo-brazil-room-suite-junior.jpg",
  "Latin Luxury Stays", "https://latinluxurystays.com/rosewood-sao-paulo-lart-du-luxe-bresilien-a-cidade-matarazzo/", ""),
 ("restaurant", "Taraz restaurant dining room, South American cuisine, empty and set for service",
  "https://images.rosewoodhotels.com/is/image/rwhg/RWSPO_DINING_TARAZ_LANDSCAPE:WIDE-LARGE-16-9",
  "Rosewood Hotels (official)", "https://m.rosewoodhotels.com/en/sao-paulo/dining/taraz", ""),
 ("restaurant", "Le Jardin restaurant interior, dark wood panelling and warm ambient lighting",
  "https://images.rosewoodhotels.com/is/image/rwhg/RWSPO_RestaurantsAndBars_LeJardin",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/dining/le-jardin", ""),
 ("restaurant", "Le Jardin restaurant at daytime, high ceilings and large windows overlooking greenery",
  "https://picasso.rosewoodhotelgroup.com/transform/6b6938c4-ad15-4da8-8e6c-24a5f56d5894/RWSPO_3-0_Brand-com_Assets_Facilities_FB_LeJardin-4",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/dining/le-jardin", ""),
 ("restaurant", "Le Jardin restaurant at night, dark wood, elaborate lighting and patterned flooring",
  "https://picasso.rosewoodhotelgroup.com/transform/9ee49651-2d54-46b1-9e5a-3e27ab063be5/RWSPO_3-0_Brand-com_Assets_Facilities_FB_LeJardin_Night",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/dining/le-jardin", ""),
 ("restaurant", "Blaise restaurant interior, high wooden beamed ceiling and rustic warm seating",
  "https://picasso.rosewoodhotelgroup.com/transform/e0ba8b54-c3e3-4269-a72c-bee49bb22d8c/RWSPO_3-0_Brand-com_Assets_Facilities_Blaise",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/dining/blaise", ""),
 ("restaurant", "Blaise restaurant dining room with wooden beams, bar area and set tables",
  "https://secure.s.forbestravelguide.com/img/properties/rosewood-sao-paulo/rosewood-sao-paolo-blaise-restaurant-dining-room.jpg",
  "Forbes Travel Guide", "https://www.ForbesTravelGuide.com/hotels/sao-paulo-brazil/rosewood-sao-paulo", ""),
 ("restaurant", "Le Jardin restaurant interior at night, elegant dining space with no people",
  "https://planetescape.pl//app/uploads/2024/12/Rosewood-Sao-Paulo-Le-Jardin.jpg",
  "Planetescape", "https://planetescape.pl/en/luxury/hotels/brazil-sao-paulo-rosewood-sao-paulo/", ""),
 ("bar", "Rabo di Galo jazz bar interior, dimly lit lounge with theatrical painted ceiling",
  "https://picasso.rosewoodhotelgroup.com/transform/9973549e-2bbd-4346-a604-a93694a1409b/RWSPO_3-0_Brand-com_Assets_HERO_FB_RaboDiGalo",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo", ""),
 ("bar", "Rabo di Galo bar wide view toward the fireplace, ornate ceiling with gold accents",
  "https://hoteldesigns.net/wp-content/uploads/2022/01/Rabo-di-Galo-Bar-Wide-view-toward-fireplace.jpg",
  "Hotel Designs", "https://hoteldesigns.net/latest-hotel-review/miniview-rosewood-sao-paulo-magnificent-on-every-level/", ""),
 ("bar", "Rabo di Galo bar decorative wall, dark wood and music-themed ornament (Philippe Starck)",
  "https://www.starck.fr/00DATA/cms/architecture/cidade-matarazzo/rabo-di-galo-bar-decorative-wall-final.jpg",
  "Philippe Starck (official site)", "https://www.starck.fr/cidade-matarazzo-rosewood-sao-paulo-p2494", "Philippe Starck"),
 ("lobby", "Hotel interior opening onto a lush green garden area, lounge seating and natural light",
  "https://retaildesignblog.net/wp-content/uploads/2016/11/Rosewood-Hotel-and-Spa-by-Philippe-Starck-Sao-Paulo-Brazil.jpg",
  "Retail Design Blog", "https://retaildesignblog.net/2016/11/20/rosewood-hotel-and-spa-by-philippe-starck-sao-paulo-brazil/", "Philippe Starck"),
 ("lobby", "Hotel entrance at night, warmly lit lobby blending indoor and outdoor space",
  "https://avkvjwahqyirikmdinyv.supabase.co/storage/v1/object/public/projetos_sonhos_concretizados/1772212446962-q0o8nz3kobp.webp",
  "Tora Brasil", "https://torabrasil.com.br/sonhos-concretizados", ""),
 ("church", "Santa Luzia Chapel interior, ornate aisle with floral arrangements leading to the altar",
  "https://images.rosewoodhotels.com/is/image/rwhg/RWSPO_MeetingsandEvents_SantaLuziaChapel_NewHeaderImage",
  "Rosewood Hotels (official)", "https://www.rosewoodhotels.com/en/sao-paulo/events/event-space-listing/santa-luzia-chapel", ""),
 ("church", "Santa Luzia Chapel interior prepared for a wedding, peach marble walls and warm light",
  "https://eventosrosewood.com.br/wp-content/uploads/2024/12/00-capela.jpg",
  "Eventos Rosewood", "https://eventosrosewood.com.br/espacos-lista/capela-santa-luzia/", ""),
 ("art", "Hotel corridor with vibrant geometric murals, portrait artwork and numbered doors",
  "https://www.pousadasincriveis.com/wp-content/uploads/2023/04/Rosewood-SP.jpg",
  "Pousadas Incríveis", "https://www.pousadasincriveis.com/hoteis-5-estrelas-sao-paulo", ""),
 ("art", "Corridor mural of a woman's face surrounded by white flowers at the end of a hallway",
  "https://revistaunquiet.com.br/wp-content/uploads/2023/01/artes-rosewood-sao-paulo.jpg",
  "Revista Unquiet", "https://revistaunquiet.com.br/dicas/sao-paulo-469-anos-8-programas-para-fazer-na-capital-paulista/", ""),
 ("art", "Lounge with a large abstract mural covering the back wall and wooden armchairs",
  "https://www.luxurycircle.de/wp-content/uploads/Luxushotel-Rosewood-Sao-Paulo-S3.jpg",
  "Luxury Circle", "https://www.luxurycircle.de/luxushotels/rosewood-sao-paulo/", ""),
 ("art", "Long hallway with striking wall art, large portrait and colourful geometric panelling",
  "https://www.luxurycircle.de/wp-content/uploads/Luxushotel-Rosewood-Sao-Paulo-S2.jpg",
  "Luxury Circle", "https://www.luxurycircle.de/luxushotels/rosewood-sao-paulo/", ""),
 ("art", "Quiet outdoor courtyard with wooden benches before a large abstract mosaic wall",
  "https://images.adsttc.com/media/images/5db1/9bb8/3312/fd22/3f00/04a0/slideshow/17129PR141112-001D.jpg?1571920816",
  "ArchDaily", "https://www.archdaily.com/928648/cidade-matarazzo-masterplan-jean-nouvel", ""),
]

UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36",
      "Accept": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8",
      "Referer": "https://www.google.com/"}

def fetch(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

results = []  # dicts
seen_md5 = {}
for i, (scene, theme, url, src_name, page, photog) in enumerate(CANDS, 1):
    try:
        data = fetch(url)
    except Exception as e:
        print(f"[{i:02d}] FAIL download {scene}: {e} :: {url[:90]}")
        continue
    try:
        im = Image.open(io.BytesIO(data))
        im.load()
    except Exception as e:
        print(f"[{i:02d}] FAIL not-image {scene}: {e} :: {url[:90]}")
        continue
    w, h = im.size
    fmt = im.format
    orient = "portrait" if h > w else ("square" if h == w else "landscape")
    ok = (w >= 1600) if orient != "landscape" else (w >= 2400)
    # also require height sane
    print(f"[{i:02d}] {scene:10s} {fmt} {w}x{h} {orient:9s} {'OK ' if ok else 'REJECT size'} :: {url[:80]}")
    if not ok:
        continue
    if im.mode not in ("RGB", "L"):
        im = im.convert("RGB")
    elif im.mode == "L":
        im = im.convert("RGB")
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=92)
    b = buf.getvalue()
    md5 = hashlib.md5(b).hexdigest()
    if md5 in seen_md5:
        print(f"[{i:02d}] DUP of {seen_md5[md5]}")
        continue
    seen_md5[md5] = i
    results.append(dict(idx=i, scene=scene, theme=theme, url=url, src=src_name,
                        page=page, photog=photog, w=w, h=h, orient=orient,
                        md5=md5, data=b))

print(f"\nKEPT {len(results)} images")
for j, r in enumerate(results, 1):
    fn = f"rosewood-{j:02d}.jpg"
    with open(os.path.join(SRC, fn), "wb") as f:
        f.write(r["data"])
    r["file"] = fn
    print(f"{fn}  {r['scene']:10s} {r['w']}x{r['h']} {r['orient']:9s} md5={r['md5'][:10]} :: {r['theme'][:70]}")

import json
with open(os.path.join(SRC, "_results.json"), "w") as f:
    json.dump([{k: v for k, v in r.items() if k != "data"} for r in results], f, indent=2, ensure_ascii=False)
print("saved _results.json")
