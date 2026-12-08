"""UC bachelor's degrees by Asian subgroup and by field, read from the public
UC Information Center Tableau dashboards.

Usage (from the analysis folder):
    pip install playwright && python -m playwright install chromium
    python uc_degrees.py

Output: uc_degrees.json (pasted into SITE_DATA.ucDegrees and the UC Degrees tab).
The dashboards only publish field of study for broad race groups and detailed
Asian subgroups without field of study, so the two tables cannot be combined.
Dashboard filters change over time; check the printed years match the site.
"""
import asyncio, json
from playwright.async_api import async_playwright

BASE = "https://visualizedata.ucop.edu/t/Public/views/"
VIEWS = {
    "subgroups": BASE + "Disaggregateddata/DegreeRecipients?:embed=y&:showVizHome=no",
    "fields_all": BASE + "UCDegreesAwardedDataTables/UGdisc_?:embed=y&:showVizHome=no",
    "fields_asian": BASE + "UCDegreesAwardedDataTables/UGdisc_?:embed=y&:showVizHome=no&Ethnicity=Asian",
}

async def bootstrap(url):
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(); got = []
        async def on(r):
            if "bootstrapSession" in r.url: got.append(await r.text())
        pg.on("response", on)
        await pg.goto(url, timeout=90000); await pg.wait_for_timeout(15000); await b.close()
        return got[-1]

def parse(text):
    parts, i = [], 0
    while i < len(text):
        j = text.index(";", i); n = int(text[i:j]); parts.append(text[j + 1:j + 1 + n]); i = j + 1 + n
    d = json.loads(parts[1])
    pool = {}
    for seg in d["secondaryInfo"]["presModelMap"]["dataDictionary"]["presModelHolder"]["genDataDictionaryPresModel"]["dataSegments"].values():
        for col in seg["dataColumns"]: pool.setdefault(col["dataType"], []).extend(col["dataValues"])
    out = {}
    zones = d["secondaryInfo"]["presModelMap"]["vizData"]["presModelHolder"]["genPresModelMapPresModel"]["presModelMap"]
    for ws, v in zones.items():
        pd_ = v["presModelHolder"]["genVizDataPresModel"]["paneColumnsData"]
        cols = {}
        for c, pc in zip(pd_["vizDataColumns"], pd_["paneColumnsList"][0]["vizPaneColumns"]):
            name = c.get("fieldCaption")
            if name: cols[name] = [None if a < 0 else pool[c["dataType"]][a] for a in pc.get("aliasIndices", [])]
        out[ws] = cols
    return out

async def main():
    raw = {k: parse(await bootstrap(u)) for k, u in VIEWS.items()}
    det = raw["subgroups"]["Detailed degrees"]
    years = sorted(set(det["ACADEMIC_YEAR"])); latest = years[-1]
    subgroups = {c: v for b, c, y, v in zip(det["Broad category"], det["Category"], det["ACADEMIC_YEAR"], det["AGG(Value)"])
                 if b == "Asian" and y == latest}
    fields = {}
    for key in ("fields_all", "fields_asian"):
        d = raw[key]["UG Disc"]; fy = sorted(set(d["Academic Year"]))[-1]
        for f, y, v in zip(d["Broad Discipline "], d["Academic Year"], d["AGG(Value Comma)"]):
            if y == fy: fields.setdefault(f, {})[key] = int(str(v).replace(",", ""))
    json.dump({"subgroupYear": latest, "fieldYear": fy, "subgroups": subgroups, "fields": fields},
              open("uc_degrees.json", "w"), indent=1)
    print(latest, subgroups); print(fy, fields)

asyncio.run(main())
