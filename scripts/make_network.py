#!/usr/bin/env python3
"""런던 노선과 역 자료를 만든다: UKTransit/Resources/network.json

  python3 scripts/make_network.py <받은 자료를 둘 폴더>

출처: Transport for London Unified API (api.tfl.gov.uk), 열쇠 없이 받는다.
  "Powered by TfL Open Data". 지도 자료 저작권 표시는 앱의 설정 화면에 둔다.
노선 색은 API 에 없어 아래 COLORS 에 손으로 적었다 (TfL 색 표준과 맞는지 확인 필요).
"""
import json, pathlib, re, sys, time, urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
MODES = "tube,dlr,elizabeth-line,overground"
COLORS = {
    "bakerloo": "B36305", "central": "E32017", "circle": "FFD300", "district": "00782A",
    "hammersmith-city": "F3A9BB", "jubilee": "A0A5A9", "metropolitan": "9B0056", "northern": "000000",
    "piccadilly": "003688", "victoria": "0098D4", "waterloo-city": "95CDBA", "dlr": "00A4A7",
    "elizabeth": "6950A1", "liberty": "61686B", "lioness": "FFA600", "mildmay": "006FE6",
    "suffragette": "18A95D", "weaver": "9B0058", "windrush": "DC241F",
}
SUFFIX = re.compile(r"\s+(Underground Station|DLR Station|Rail Station|Station|\(London\))$")


def get(url, cache):
    if not cache.exists():
        req = urllib.request.Request(url, headers={"User-Agent": "transit-data-fetch/1.0"})
        cache.write_bytes(urllib.request.urlopen(req, timeout=60).read())
        time.sleep(0.5)
    return json.loads(cache.read_text(encoding="utf8"))


def clean(name):
    # 한 번만 뗀다: "Battersea Power Station Underground Station" 의 앞 Station 은 이름이다
    name = SUFFIX.sub("", name, count=1)
    # 뒤에 남는 꼬리: "Paddington (H&C Line)-Underground", "Stratford (London)"
    return re.sub(r"(-Underground|\s+\(London\))$", "", name)


def main(raw):
    raw.mkdir(parents=True, exist_ok=True)
    lines, stations, merged = [], {}, {}
    for line in get(f"https://api.tfl.gov.uk/Line/Mode/{MODES}", raw / "lines.json"):
        seq = get(f"https://api.tfl.gov.uk/Line/{line['id']}/Route/Sequence/outbound", raw / f"{line['id']}.json")
        # 역: 이름과 묶음(같은 건물의 다른 교통수단)이 같으면 한 역으로 본다
        for st in [sp for q in seq["stopPointSequences"] for sp in q["stopPoint"]] + seq["stations"]:
            if "lat" not in st:
                continue
            name = clean(st["name"])
            group = st.get("topMostParentId") or st["id"]
            key = merged.setdefault((group, name), st["id"])
            merged[st["id"]] = key
            stations.setdefault(key, {"id": key, "name": name, "lat": round(st["lat"], 5), "lng": round(st["lon"], 5),
                                      "group": group, "zone": st.get("zone")})
        patterns = []
        for route in seq["orderedLineRoutes"]:
            stops = [merged[s] for s in route["naptanIds"] if s in merged]
            if len(stops) > 1 and stops not in [p["stops"] for p in patterns]:
                via = route["name"].partition(" via ")[2].strip()
                patterns.append({"from": stations[stops[0]]["name"], "to": stations[stops[-1]]["name"],
                                 "via": via or None, "stops": stops})
        patterns.sort(key=lambda p: -len(p["stops"]))
        lines.append({"id": line["id"], "name": line["name"], "mode": line["modeName"],
                      "color": COLORS[line["id"]], "patterns": patterns})
    used = {s for l in lines for p in l["patterns"] for s in p["stops"]}
    out = {"source": "Transport for London Unified API", "lines": lines,
           "stations": sorted((s for s in stations.values() if s["id"] in used), key=lambda s: s["name"])}
    path = ROOT / "UKTransit/Resources/network.json"
    path.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf8")
    print(path, "노선", len(lines), "역", len(out["stations"]), "행선지 갈래", sum(len(l["patterns"]) for l in lines))


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]))
