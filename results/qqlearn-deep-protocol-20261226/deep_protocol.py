#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Text-only idea/authority extraction from official protocol & ecosystem docs, on a disposable cloud runner."""
import html, json, os, re, urllib.request
from pathlib import Path

SOURCES = [
    ("OneBot v11 API 规范", "https://raw.githubusercontent.com/bot-universe/OneBot/v11/docs/api.md"),
    ("OneBot v11 简介", "https://raw.githubusercontent.com/bot-universe/OneBot/v11/README.md"),
    ("OneBot v11 实现列表", "https://raw.githubusercontent.com/bot-universe/OneBot/v11/docs/ecosystem.md"),
    ("QQ开放平台机器人FAQ", "https://bot.q.qq.com/wiki/develop/faq/"),
    ("QQ开放平台机器人简介", "https://bot.q.qq.com/wiki/develop/"),
    ("NapCat 文档首页", "https://napcat.neko/"),
    ("NapCatQQ README", "https://raw.githubusercontent.com/NapCatQQ/NapCat/main/README.md"),
    ("Lagrange.Core README", "https://raw.githubusercontent.com/LagrangeDev/Lagrange.Core/master/README.md"),
    ("go-cqhttp README", "https://raw.githubusercontent.com/Mrs4s/go-cqhttp/master/README.md"),
    ("Icalingua++ README", "https://raw.githubusercontent.com/Icalingua-plus-plus/Icalingua-plus-plus/master/README.md"),
    ("MYQQ README", "https://raw.githubusercontent.com/whitechi73/MYQQ/master/README.md"),
    ("QQ群官网", "https://qun.qq.com/"),
    ("腾讯QQ安全中心", "https://aq.qq.com/"),
]
DESIGN = re.compile(r"set_group_add_request|send_group_join_request|join_group|add_group|"
                    r"加群|入群|申请|审批|邀请|群主|管理员|个人主体|机器人|风控|封号|限制|"
                    r"登录|扫码|协议|onebot|websocket|http api|权限|验证码|审核|群聊|"
                    r"api_removed|deprecated|removed|不.*支持|仅.*支持", re.I)
UA = "Mozilla/5.0"

def fetch(url, timeout=18):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read(400000)
            return {"url": url, "status": r.status, "text": raw.decode("utf-8", "replace")}
    except Exception as e:
        return {"url": url, "error": f"{type(e).__name__}: {str(e)[:120]}"}

def clean(s):
    s = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", s)
    s = html.unescape(re.sub(r"(?s)<[^>]+>", "\n", s))
    return "\n".join(re.sub(r"\s+", " ", x).strip() for x in s.splitlines() if len(x.strip()) >= 2)

def main():
    out = []
    for name, url in SOURCES:
        print("DOC", name, flush=True)
        r = fetch(url)
        rec = {"name": name, "url": url, "status": r.get("status"), "error": r.get("error")}
        if "text" in r:
            txt = clean(r["text"]) if "<" in r["text"][:2000] else r["text"]
            lines = [ln[:280] for ln in txt.splitlines() if DESIGN.search(ln) and 4 <= len(ln) <= 280]
            # dedup keeping order
            seen, uniq = set(), []
            for ln in lines:
                if ln not in seen:
                    seen.add(ln); uniq.append(ln)
            rec["text_chars"] = len(txt)
            rec["design_lines"] = uniq[:70]
        out.append(rec)
    p = Path(os.environ.get("CLOUD_RESULT_DIR", ".")) / "deep_protocol.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("DONE", p, p.stat().st_size, flush=True)

if __name__ == "__main__":
    main()
