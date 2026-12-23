
import os, json, base64, urllib.request, ssl, gzip, io, time
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
CTX = ssl._create_unverified_context()
UA = {"User-Agent": "OmniVirtualIntel/1.0", "Accept": "application/vnd.github+json",
      "Authorization": "Bearer " + str(TOKEN)}
def api(method, path, payload=None, timeout=40):
    data = json.dumps(payload, ensure_ascii=False).encode() if payload is not None else None
    req = urllib.request.Request("https://api.github.com" + path, data=data, headers=UA, method=method)
    with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
        b = r.read()
        return json.loads(b.decode()) if b else {}
def put(path, raw, msg):
    p = "/repos/lixinyu-husn/omni-archive-01/contents/" + path
    sha = None
    try:
        sha = api("GET", p).get("sha")
    except urllib.error.HTTPError as e:
        if e.code != 404: raise
    for i in range(4):
        pl = {"message": msg, "content": base64.b64encode(raw).decode("ascii"), "branch": "main"}
        if sha: pl["sha"] = sha
        try:
            return api("PUT", p, pl, timeout=60)
        except urllib.error.HTTPError as e:
            if e.code in (409, 422) and i < 3:
                time.sleep(2 * (i + 1))
                try: sha = api("GET", p).get("sha")
                except Exception: sha = None
                continue
            raise
def gz(text, path, msg):
    raw = gzip.compress(text.encode("utf-8"), compresslevel=6)
    put(path, raw, msg)
    return len(text.encode("utf-8")), len(raw)

import urllib.parse, datetime, concurrent.futures
def titles(lang, max_pages):
    all_t, errs = [], []
    cont = {}
    for _ in range(max_pages):
        q = {"action": "query", "list": "allpages", "aplimit": "500", "apnamespace": "0", "format": "json"}
        q.update(cont)
        u = "https://" + lang + ".wikipedia.org/w/api.php?" + urllib.parse.urlencode(q)
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "OmniVirtualIntel/1.0"})
            with urllib.request.urlopen(req, timeout=25, context=CTX) as r:
                d = json.loads(r.read().decode())
        except Exception as e:
            errs.append(str(e)[:150])
            break
        all_t.extend([p["title"] for p in (d.get("query") or {}).get("allpages", [])])
        if "continue" not in d: break
        cont = d["continue"]
    return all_t, errs
shards = []
for lang, pages in [("zh", 120), ("en", 120)]:
    ts, errs = titles(lang, pages)
    raw_n, comp_n = gz("\n".join(ts), "shards/wiki_titles_%s.txt.gz" % lang, "Wikipedia %s titles" % lang)
    shards.append({"lang": lang, "count": len(ts), "raw": raw_n, "gz": comp_n,
                   "errors": errs[:2], "shard": "wiki_titles_%s.txt.gz" % lang})
out = {"source": "Wikipedia allpages enumeration", "shards": shards,
       "total_titles": sum(s["count"] for s in shards),
       "at": datetime.datetime.now(datetime.timezone.utc).isoformat()}
put("shards/wiki_titles_manifest.json", json.dumps(out, ensure_ascii=False, indent=2).encode(), "Wikipedia titles manifest")
open(os.path.join(os.environ["CLOUD_RESULT_DIR"], "_result.json"), "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=2))
print("wiki titles", out["total_titles"])
