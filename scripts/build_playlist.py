#!/usr/bin/env python3
"""StoreTV : construit playlist/storetv.m3u depuis iptv-org (France)."""
import re, sys, datetime, urllib.request
from concurrent.futures import ThreadPoolExecutor

SRC = sys.argv[1] if len(sys.argv) > 1 else "https://iptv-org.github.io/iptv/countries/fr.m3u"
OUT_M3U = "playlist/storetv.m3u"
OUT_SRC = "playlist/sources.md"
UA = {"User-Agent": "VLC/3.0 StoreTV"}

# Chaînes payantes à ne jamais inclure
BLOCK = re.compile(
    r"(?i)canal\s*\+|canal\s*plus|bein|rmc\s*sport|cin[eé]\s*\+|ocs|eurosport|"
    r"disney|paramount|netflix|dazn|sfr\s*sport|ligue\s*1\+|prime\s*video"
)

def get(url, timeout=20):
    req = urllib.request.Request(url, headers=UA)
    return urllib.request.urlopen(req, timeout=timeout)

def parse(text):
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    for i, l in enumerate(lines):
        if l.startswith("#EXTINF") and i + 1 < len(lines) and lines[i + 1].startswith("http"):
            yield l, lines[i + 1]

def alive(item):
    info, url = item
    try:
        with get(url, timeout=10) as r:
            if r.status == 200:
                head = r.read(2048).decode("utf-8", "ignore")
                if "#EXTM3U" in head or "#EXT-X" in head or r.headers.get_content_type().startswith(("video", "application")):
                    return item
    except Exception:
        pass
    return None

def name(info):
    return info.split(",", 1)[-1].strip()

def main():
    raw = get(SRC).read().decode("utf-8", "ignore")
    items = list(parse(raw))
    total = len(items)

    items = [i for i in items if not BLOCK.search(i[0])]
    items = [i for i in items if "user:" not in i[1] and "password=" not in i[1].lower()]
    items = [i if i[1].startswith("https") else i for i in items]

    with ThreadPoolExecutor(30) as ex:
        ok = [i for i in ex.map(alive, items) if i]

    seen, final = set(), []
    for info, url in ok:
        if url not in seen:
            seen.add(url)
            final.append((info, url))
    final.sort(key=lambda x: name(x[0]).lower())

    today = datetime.date.today().isoformat()
    with open(OUT_M3U, "w", encoding="utf-8") as f:
        f.write("#EXTM3U\n")
        for info, url in final:
            f.write(f"{info}\n{url}\n")

    with open(OUT_SRC, "w", encoding="utf-8") as f:
        f.write("# Sources des chaînes\n\n")
        f.write(f"Source : {SRC}\nGénéré le : {today}\n\n")
        f.write("| Chaîne | URL du flux | Vérifié le | Statut |\n|---|---|---|---|\n")
        for info, url in final:
            f.write(f"| {name(info)} | {url} | {today} | OK (à valider côté droits) |\n")

    print(f"{total} lues, {len(items)} après filtre, {len(final)} valides")

if __name__ == "__main__":
    main()
