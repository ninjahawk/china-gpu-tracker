"""Fetch every public source used by the analysis and record where/when it came from.

Writes:
  data/raw/repos/<name>/        full clones at the pinned commits (gitignored, large)
  data/raw/evidence/...         the specific files the analysis reads (committed)
  data/raw/MANIFEST.json        url, commit, sha256 and fetch time for every artefact

Re-running is idempotent: existing clones are verified against the pinned commit
instead of being downloaded again.
"""
import hashlib
import json
import os
import subprocess
import sys
import tarfile
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw")
REPOS = os.path.join(RAW, "repos")
EVID = os.path.join(RAW, "evidence")
MANIFEST = os.path.join(RAW, "MANIFEST.json")

# Commits are the ones cited by the post (or the HEAD on the day of analysis when
# the post links to a moving branch).
REPO_PINS = {
    "KernelSchema": ("https://github.com/bcacdwk/KernelSchema",
                     ["2d5e8bd0da39182f040e0a8c9e2b66c9e33eb0e9"]),
    "atrex-kernel-agent": ("https://github.com/alibaba/atrex-kernel-agent",
                           ["ac16c190e5fd56e505c15c8ac1c59688263e9a4a"]),
    "gc-moe": ("https://github.com/alibaba/gc-moe",
               ["740d1f9d2b0090d23a188e3d841e0b75e6cb0c9c"]),
    "rtp-llm": ("https://github.com/alibaba/rtp-llm",
                ["e140b0a3d04371099b30195509b83c8721ff4af1",
                 "bddcc05f8ec1601bb228e75509af15704889a781",
                 "cbccbf610304080c048a6e5e3519499148f79e88",
                 "fda7e789dc76a32ecab2c4169e6dd6e1c62bee49"]),
}

# Single files pulled out of the pinned commits for the reproduction checks.
REPO_FILES = [
    ("rtp-llm", "e140b0a3d04371099b30195509b83c8721ff4af1",
     "example/k3/main_migration/HANDOFF_BF16_20260925.md"),
    ("rtp-llm", "bddcc05f8ec1601bb228e75509af15704889a781",
     "docs/glm53_decode_optimization_20261104.md"),
    ("rtp-llm", "cbccbf610304080c048a6e5e3519499148f79e88",
     "rtp_llm/flexlb/tools/whale_mock/README.md"),
    ("rtp-llm", "fda7e789dc76a32ecab2c4169e6dd6e1c62bee49",
     "docs/remote_jit_cache_warmup_comparison.md"),
    ("atrex-kernel-agent", "ac16c190e5fd56e505c15c8ac1c59688263e9a4a",
     "orchestrator/optimize.py"),
    ("gc-moe", "740d1f9d2b0090d23a188e3d841e0b75e6cb0c9c",
     "docs/sm100/gb200_gc_moe.md"),
    ("gc-moe", "740d1f9d2b0090d23a188e3d841e0b75e6cb0c9c",
     "docs/sm90/h100_gc_moe.md"),
]

URLS = {
    # NVIDIA's list of PCI device IDs supported by the driver seen in the data.
    "nvidia_supportedchips_580.105.08.html":
        "https://download.nvidia.com/XFree86/Linux-x86_64/580.105.08/README/supportedchips.html",
    # NVIDIA's compute-capability table.
    "nvidia_cuda_gpus.html": "https://developer.nvidia.com/cuda/gpus",
    # Alibaba Cloud region table: site code na130 -> cn-wulanchabu (Ulanqab).
    "aliyun_regional_name_change.html":
        "https://help.aliyun.com/zh/user-center/product-overview/regional-name-change-announcement",
}

LW_POST_ID = "HEDCE4bbWJymkg4yv"
LW_COMMENT_ID = "ojc9uCboG7f956Hg4"
LW_GRAPHQL = "https://www.lesswrong.com/graphql"

UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) research-fetch"}


def now():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git(cwd, *args, check=True):
    return subprocess.run(["git", *args], cwd=cwd, check=check,
                          capture_output=True, text=True).stdout


def ensure_repo(name, url, commits):
    path = os.path.join(REPOS, name)
    if not os.path.isdir(os.path.join(path, ".git")):
        os.makedirs(path, exist_ok=True)
        git(path, "init", "-q")
        git(path, "remote", "add", "origin", url)
    for c in commits:
        have = subprocess.run(["git", "cat-file", "-e", c + "^{commit}"], cwd=path,
                              capture_output=True).returncode == 0
        if not have:
            print(f"  fetching {name}@{c[:10]}", flush=True)
            git(path, "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", c)
    # working tree = first pinned commit (KernelSchema/atrex/gc-moe are read from disk)
    head = git(path, "rev-parse", "HEAD", check=False).strip()
    if head != commits[0] and name != "rtp-llm":
        git(path, "-c", "advice.detachedHead=false", "checkout", "-q", commits[0])
    return path


def fetch_url(url, dest, data=None, headers=None):
    req = urllib.request.Request(url, data=data, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=120) as r:
        body = r.read()
    with open(dest, "wb") as f:
        f.write(body)


def lw_query(dest, query):
    fetch_url(LW_GRAPHQL, dest, data=json.dumps({"query": query}).encode(),
              headers={"Content-Type": "application/json"})


def main():
    os.makedirs(REPOS, exist_ok=True)
    os.makedirs(EVID, exist_ok=True)
    manifest = json.load(open(MANIFEST)) if os.path.exists(MANIFEST) else {}
    manifest.setdefault("repos", {})
    manifest.setdefault("files", {})

    # 1. the post and the comment
    post = os.path.join(RAW, "lw_post.json")
    com = os.path.join(RAW, "lw_comments.json")
    if not os.path.exists(post) or "--refresh" in sys.argv:
        lw_query(post, '{ post(input:{selector:{_id:"%s"}}) { result { title postedAt '
                       'user { displayName } contents { markdown } } } }' % LW_POST_ID)
        lw_query(com, '{ comments(input:{terms:{view:"postCommentsNew", postId:"%s", limit:200}}) '
                      '{ results { _id parentCommentId postedAt baseScore user { displayName } '
                      'contents { markdown } } } }' % LW_POST_ID)
    for p, url in ((post, f"https://www.lesswrong.com/posts/{LW_POST_ID}"),
                   (com, f"https://www.lesswrong.com/posts/{LW_POST_ID}?commentId={LW_COMMENT_ID}")):
        rel = os.path.relpath(p, ROOT)
        old = manifest["files"].get(rel, {})
        digest = sha256(p)
        manifest["files"][rel] = {"url": url, "via": LW_GRAPHQL, "sha256": digest,
                                  "fetched": old.get("fetched") if old.get("sha256") == digest
                                  else time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(os.path.getmtime(p)))}

    # 2. repositories at pinned commits
    for name, (url, commits) in REPO_PINS.items():
        print(f"repo {name}", flush=True)
        ensure_repo(name, url, commits)
        prev = manifest["repos"].get(name, {})
        manifest["repos"][name] = {"url": url, "commits": commits,
                                   "fetched": prev.get("fetched") or now()}

    # 3. specific files from pinned commits
    for name, commit, path in REPO_FILES:
        dest = os.path.join(EVID, name, commit[:10], path)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if not os.path.exists(dest):
            blob = subprocess.run(["git", "show", f"{commit}:{path}"],
                                  cwd=os.path.join(REPOS, name), check=True,
                                  capture_output=True).stdout
            open(dest, "wb").write(blob)
        rel = os.path.relpath(dest, ROOT)
        prev = manifest["files"].get(rel, {})
        manifest["files"][rel] = {
            "url": f"{REPO_PINS[name][0]}/blob/{commit}/{path}",
            "sha256": sha256(dest), "fetched": prev.get("fetched") or now()}

    # 4. KernelSchema evidence subset: every file carrying a GPU UUID, a host name or
    #    ncu device attributes, packed so the analysis can run without the 700 MB clone.
    ks = os.path.join(REPOS, "KernelSchema")
    tar = os.path.join(EVID, "kernelschema_gpu_records.tar.gz")
    # rebuilt from the pinned clone on every run (byte-deterministic), so the analysis input
    # always matches the commit; without a clone the committed archive is used as-is
    if os.path.isdir(os.path.join(ks, ".git")):
        out = subprocess.run(
            ["grep", "-rIlE", "--exclude-dir=.git",
             r'gpu_uuid|GPU-[0-9a-f]{8}-|pci_bus_id|agate-l20d|"host":|device__attribute_display_name', "."],
            cwd=ks, capture_output=True, text=True).stdout.split()
        files = sorted(p[2:] for p in out)
        import gzip

        def norm(ti):  # byte-identical archive on every run
            ti.mtime, ti.uid, ti.gid, ti.uname, ti.gname, ti.mode = 0, 0, 0, "", "", 0o644
            return ti
        with gzip.GzipFile(tar, "wb", mtime=0) as gz, tarfile.open(fileobj=gz, mode="w") as t:
            for f in files:
                t.add(os.path.join(ks, f), arcname=f, filter=norm)
        print(f"  packed {len(files)} KernelSchema files", flush=True)
    rel = os.path.relpath(tar, ROOT)
    prev = manifest["files"].get(rel, {})
    manifest["files"][rel] = {
        "url": REPO_PINS["KernelSchema"][0] + "/tree/" + REPO_PINS["KernelSchema"][1][0],
        "note": "subset: files matching gpu_uuid / GPU-<uuid> / pci_bus_id / agate-l20d / host / display_name",
        "sha256": sha256(tar), "fetched": prev.get("fetched") or now()}

    # 5. NVIDIA reference pages
    for fname, url in URLS.items():
        dest = os.path.join(EVID, fname)
        if not os.path.exists(dest) or "--refresh" in sys.argv:
            try:
                fetch_url(url, dest)
            except Exception as e:  # keep going; reproduce.py reports the gap
                print(f"  WARN could not fetch {url}: {e}")
                continue
        rel = os.path.relpath(dest, ROOT)
        prev = manifest["files"].get(rel, {})
        manifest["files"][rel] = {"url": url, "sha256": sha256(dest),
                                  "fetched": prev.get("fetched") if prev.get("sha256") == sha256(dest) else now()}

    json.dump(manifest, open(MANIFEST, "w"), indent=1, sort_keys=True)
    print("manifest:", os.path.relpath(MANIFEST, ROOT))


if __name__ == "__main__":
    main()
