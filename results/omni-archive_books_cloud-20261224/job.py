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

out = {"platform": "Internet Archive / Gutenberg"}
try:
    d = getj("https://archive.org/advancedsearch.php?q=subject%3Acomputer&fl%5B%5D=identifier,title,creator,year&rows=50&page=1&output=json", 20)
    out["archive"] = d.get("response", {}).get("docs")
except Exception as e:
    out["archive_error"] = str(e)[:180]
try:
    import re
    html = gett("https://www.gutenberg.org/ebooks/search/?sort_order=downloads", 15)
    out["gutenberg"] = [{"id": i, "title": t.strip()} for i, t in re.findall(r'href="/ebooks/(\d+)"[^>]*>([^<]{2,160})<', html)[:60]]
except Exception as e:
    out["gutenberg_error"] = str(e)[:180]
open(os.path.join(OUT, "_result.json"), "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=2))
print("archive", len(out.get("archive") or []), "gutenberg", len(out.get("gutenberg") or []))
