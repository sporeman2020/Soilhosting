"""Rebuild index.json: the list of every map Soilhosting serves, for Soilguessr to read.

    python -I tools/build_index.py

Each map file in maps/ and world/ is a JSON object {"name", "spots": [...]} (each under 3 MB). The index gives each
map's id (its file name), name, number of spots, size and path, so the game can show the list and then load only
the map it plays on. Standard library only.
"""
import json
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
LIMIT = 3 * 1024 * 1024


def main():
    maps = []
    for folder in ("world", "maps"):
        d = os.path.join(ROOT, folder)
        if not os.path.isdir(d):
            continue
        for f in sorted(os.listdir(d)):
            if not f.endswith(".json"):
                continue
            p = os.path.join(d, f)
            size = os.path.getsize(p)
            if size > LIMIT:
                print("skipped (over 3 MB):", folder + "/" + f)
                continue
            with open(p, encoding="utf-8") as fh:
                m = json.load(fh)
            spots = m.get("spots") or []
            maps.append({
                "id": f[:-5],
                "name": m.get("name") or f[:-5],
                "about": m.get("about") or "",
                "spots": len(spots),
                "withSoil": sum(1 for s in spots if isinstance(s, dict) and s.get("soil")),
                "bytes": size,
                "path": folder + "/" + f,
                "world": folder == "world",
            })
    out = {"site": "Soilhosting", "for": "https://soilguessr.com", "maps": maps}
    with open(os.path.join(ROOT, "index.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print(len(maps), "maps in index.json")


if __name__ == "__main__":
    main()
