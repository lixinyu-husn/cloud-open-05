#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Text-only doc/idea extraction for 15 closed-source QQ group-join tools on a disposable cloud runner.
ONLY fetches HTML/text pages; NEVER downloads or executes any exe/zip/rar/binary sample.
"""
import html, json, os, re, subprocess, urllib.parse, urllib.request
from pathlib import Path

PAGES = [
    ("易加王QQ自动加群搜群软件", "https://www.duote.com/soft/1010029.html"),
    ("白纸Robot", "https://www.jb51.net/softs/94138.html"),
    ("千鱼QQ群搜索与批量加群专家", "https://www.crsky.com/soft/24506.html"),
    ("小烤包2014QQ批量自动加群", "https://www.crsky.com/soft/70869.html"),
    ("戈壁QQ自动批量加群加好友", "https://www.crsky.com/soft/73630.html"),
    ("阿杰模拟加群软件", "https://www.crsky.com/soft/80604.html"),
    ("天缘QQ批量加群软件", "https://www.crsky.com/soft/69518.html"),
    ("十二路QQ批量加群软件", "https://www.crsky.com/soft/68622.html"),
    ("精软QQ批量加群软件", "https://www.crsky.com/soft/73765.html"),
    ("易信QQ批量加群工具", "https://www.crsky.com/soft/41050.html"),
    ("随风QQ全自动加群", "https://www.crsky.com/soft/45664.html"),
    ("小汉堡免费批量QQ加群", "https://www.crsky.com/soft/70716.html"),
    ("番薯QQ批量加群工具", "https://www.crsky.com/list/jiaqunruanjian_3.html"),
    ("QQ-SG群采集器(飞书引流)", "https://share.feijipan.com/s/eMhYUCjQ"),
    ("新版Q加群软件(飞书引流)", "https://share.feijipan.com/s/uyhXRBRh"),
]
DESIGN = re.compile(r"加群|搜群|群采集|入群|答题|问题|验证|打码|验证码|风控|封号|限速|间隔|批量|"
                    r"导入|导出|群号|关键词|扫描|协议|注入|登录|密码|扫码|QQ版本|老版|修改版|"
                    r"每日|上限|群主|同意|审核|自动|后台|线程|托管|会员|破解|免费|的原理|步骤", re.I)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"

def fetch(url, timeout=18):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "zh-CN,zh;q=0.9"})
        with urllib.request.urlopen(req, timeout=timeout) as r:
            ct = (r.headers.get("Content-Type") or "").lower()
            if not any(t in ct for t in ("text/", "html", "json", "xml")):
                return {"url": url, "status": r.status, "skipped_content_type": ct}
            raw = r.read(300000)
            enc = "utf-8"
            m = re.search(rb"charset=[\"']?([a-zA-Z0-9_-]+)", raw[:4000], re.I)
            if m:
                enc = m.group(1).decode("ascii", "replace")
            txt = raw.decode(enc, "replace")
            return {"url": url, "status": r.status, "ct": ct, "html": txt}
    except Exception as e:
        return {"url": url, "error": f"{type(e).__name__}: {str(e)[:120]}"}

def visible_text(h):
    h = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", h)
    h = re.sub(r"(?s)<!--.*?-->", " ", h)
    t = html.unescape(re.sub(r"(?s)<[^>]+>", "\n", h))
    lines = [re.sub(r"\s+", " ", x).strip() for x in t.splitlines()]
    return "\n".join(x for x in lines if len(x) >= 2)

def analyze(name, url):
    rec = {"tool": name, "page": url}
    r = fetch(url)
    rec["http_status"] = r.get("status")
    if r.get("error"):
        rec["error"] = r["error"]
        return rec
    if "html" not in r:
        rec["note"] = r.get("skipped_content_type", "no html")
        return rec
    txt = visible_text(r["html"])
    rec["text_chars"] = len(txt)
    # keep design-relevant lines (description / features / steps / disclaimer), dedup
    lines = []
    seen = set()
    for ln in txt.splitlines():
        if DESIGN.search(ln) and 4 <= len(ln) <= 450 and ln not in seen:
            seen.add(ln)
            lines.append(ln)
    rec["design_lines"] = lines[:90]
    rec["intro"] = txt[:1600]
    # same-domain help/manual/update links, text-only follow
    host = urllib.parse.urlparse(url).netloc
    links = []
    for m in re.finditer(r"(?i)<a[^>]+href=[\"']([^\"']+)[\"'][^>]*>(.*?)</a>", r["html"], re.S):
        href, label = html.unescape(m.group(1)), visible_text(m.group(2))[:60]
        if re.search(r"帮助|说明|教程|使用|更新|日志|FAQ|介绍|功能|下载说明", label, re.I):
            full = urllib.parse.urljoin(url, href)
            if urllib.parse.urlparse(full).netloc == host and full not in [x[0] for x in links]:
                links.append((full, label))
    rec["doc_links"] = links[:6]
    docs = []
    for full, label in links[:3]:
        rr = fetch(full, timeout=12)
        if "html" in rr:
            dt = visible_text(rr["html"])
            dlines = [ln for ln in dt.splitlines() if DESIGN.search(ln) and 4 <= len(ln) <= 400][:25]
            docs.append({"url": full, "label": label, "design_lines": dlines})
    rec["docs"] = docs
    return rec

def main():
    out = []
    for name, url in PAGES:
        print("DOC", name, flush=True)
        try:
            out.append(analyze(name, url))
        except Exception as e:
            out.append({"tool": name, "page": url, "error": repr(e)})
    p = Path(os.environ.get("CLOUD_RESULT_DIR", ".")) / "deep_closed_docs.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("DONE", p, p.stat().st_size, flush=True)

if __name__ == "__main__":
    main()
