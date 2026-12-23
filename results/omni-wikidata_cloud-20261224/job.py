import os, json, urllib.request, ssl, datetime, concurrent.futures
OUT = os.environ["CLOUD_RESULT_DIR"]
CTX = ssl._create_unverified_context()
UA = {"User-Agent": "OmniVirtualIntel/1.0 (cloud fleet)"}
def getj(u, t=18):
    req = urllib.request.Request(u, headers=UA)
    with urllib.request.urlopen(req, timeout=t, context=CTX) as r:
        return json.loads(r.read(4*1024*1024).decode("utf-8", "replace"))
def gett(u, t=18):
    req = urllib.request.Request(u, headers=UA)
    with urllib.request.urlopen(req, timeout=t, context=CTX) as r:
        return r.read(4*1024*1024).decode("utf-8", "replace")

q = 'SELECT ?item ?itemLabel ?desc WHERE { ?item wdt:P31 wd:Q4830453 . SERVICE wikibase:label { bd:serviceParam wikibase:language "zh,en". } } LIMIT 50'
try:
    u = "https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(q)
    rows = getj(u, 25)["results"]["bindings"]
    out = {"platform": "Wikidata SPARQL", "count": len(rows),
           "items": [{"uri": x["item"]["value"], "label": x.get("itemLabel", {}).get("value"),
                      "desc": x.get("desc", {}).get("value")} for x in rows]}
except Exception as e:
    out = {"platform": "Wikidata SPARQL", "error": str(e)[:200]}
import urllib.parse
open(os.path.join(OUT, "_result.json"), "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=2))
print("wikidata", out.get("count", out.get("error")))
