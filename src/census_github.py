"""Extend the UUID census to public GitHub issues and pull requests.

The post lists the desensitized device names under which Chinese operators'
GPUs report themselves (L20D = B300, L20C = B200, ...). Anyone who pastes
`nvidia-smi -L` or `nvidia-smi -q` output into an issue leaks the board UUIDs.
This script searches issue/PR bodies for each name, stores every raw search
response (data/raw/github_search/), and extracts (UUID, device name) pairs.

Usage: python3 src/census_github.py            # use cached responses if present
       python3 src/census_github.py --refresh  # re-query the GitHub search API
Unauthenticated search allows 10 requests/minute; a full refresh takes ~15 min.
"""
import csv
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw", "github_search")
OUT = os.path.join(ROOT, "data", "derived")

# desensitized name -> the class the post (and our reproduction) maps it to
CODENAMES = {
    "L20D": "B300", "L20C": "B200", "L20B": "GB300", "L20A": "GB200",
    "L20X": "H200", "L20Y": "H800", "L20Z": "H100",
    "H20D": "H200", "H20Z": "H200", "H20G": "B300",
    "B30Z": "B300", "B20Z": "B200",
    "M403": "H200", "CF-NG-BZZ2-O": "B200",
}

TRUE_NAMES = {"GB300", "GB200", "B300", "B200", "H200", "H100", "H800", "H20"}

UUID = r"GPU-([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})"
# nvidia-smi -L:  GPU 0: NVIDIA L20D (UUID: GPU-xxxxxxxx-...)
SMI_L = re.compile(r"GPU\s+(\d+):\s*(NVIDIA\s+[A-Za-z0-9\- ]+?)\s*\(UUID:\s*" + UUID + r"\)")
ANY_UUID = re.compile(UUID)


def search(q, page):
    url = "https://api.github.com/search/issues?" + urllib.parse.urlencode(
        {"q": q, "per_page": 100, "page": page})
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                               "User-Agent": "gpu-census"})
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                time.sleep(65)
                continue
            if e.code == 422:  # beyond the 1000-result window
                return {"items": [], "total_count": 0}
            raise
    raise RuntimeError("search kept failing: " + q)


def fetch_all(refresh):
    os.makedirs(RAW, exist_ok=True)
    for code in CODENAMES:
        q = f'"NVIDIA {code}"'
        for page in range(1, 11):
            dest = os.path.join(RAW, f"{code}_p{page}.json")
            if os.path.exists(dest) and not refresh:
                d = json.load(open(dest))
            else:
                d = search(q, page)
                d["_query"] = q
                d["_fetched"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
                json.dump(d, open(dest, "w"))
                time.sleep(6.5)
            if len(d.get("items", [])) < 100:
                break


def extract():
    rows = []
    for fn in sorted(os.listdir(RAW)):
        if not fn.endswith(".json"):
            continue
        d = json.load(open(os.path.join(RAW, fn)))
        for it in d.get("items", []):
            body = it.get("body") or ""
            url = it["html_url"]
            repo = url.split("/")[3] + "/" + url.split("/")[4]
            got = set()
            for m in SMI_L.finditer(body):
                name = re.sub(r"\s+", " ", m.group(2)).strip()
                u = m.group(3).lower()
                got.add(u)
                rows.append({"uuid": u, "device_name": name, "parse": "nvidia-smi -L",
                             "url": url, "repo": repo, "created_at": it.get("created_at", "")})
            # codenames named anywhere in this body (vllm collect_env prints "GPU 0: NVIDIA H20D"
            # in one section and NVIDIA_VISIBLE_DEVICES=GPU-<uuid>,... in another)
            in_body = {c for c in CODENAMES if re.search(r"NVIDIA\s+" + re.escape(c) + r"\b", body)}
            # other UUID mentions: label from the same line (codename or true model name),
            # else from the body when it names exactly one codename, else leave unlabelled
            for line in body.splitlines():
                for m in ANY_UUID.finditer(line):
                    u = m.group(1).lower()
                    if u in got:
                        continue
                    hit = [c for c in CODENAMES if re.search(r"NVIDIA\s+" + re.escape(c) + r"\b", line)]
                    true = re.search(r"NVIDIA\s+(GB300|GB200|B300|B200|H200|H100|H800|H20)\b", line)
                    if hit:
                        name, how = "NVIDIA " + hit[0], "same-line"
                    elif true:
                        name, how = "NVIDIA " + true.group(1), "same-line (true model name)"
                    elif len(in_body) == 1:
                        name, how = "NVIDIA " + next(iter(in_body)), "single codename in body"
                    else:
                        name, how = "", "unlabelled"
                    rows.append({"uuid": u, "device_name": name, "parse": how,
                                 "url": url, "repo": repo, "created_at": it.get("created_at", "")})
                    got.add(u)
    # de-duplicate (uuid, url)
    seen, out = set(), []
    for r in rows:
        k = (r["uuid"], r["url"])
        if k not in seen:
            seen.add(k)
            code = r["device_name"].replace("NVIDIA ", "").strip()
            r["codename"] = code if code in CODENAMES else ""
            r["class"] = CODENAMES.get(code, code if code in TRUE_NAMES else "")
            out.append(r)
    os.makedirs(OUT, exist_ok=True)
    cols = ["uuid", "device_name", "codename", "class", "parse", "repo", "url", "created_at"]
    with open(os.path.join(OUT, "github_uuids.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        w.writerows(sorted(out, key=lambda r: (r["class"], r["uuid"])))
    lab = [r for r in out if r["class"]]
    print(f"github census: {len(out)} uuid mentions, {len({r['uuid'] for r in lab})} distinct labelled UUIDs")
    by = {}
    for r in lab:
        by.setdefault(r["class"], set()).add(r["uuid"])
    for c, s in sorted(by.items()):
        print(f"  {c}: {len(s)}")


if __name__ == "__main__":
    fetch_all("--refresh" in sys.argv)
    extract()
