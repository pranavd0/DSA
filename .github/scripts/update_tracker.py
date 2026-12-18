#!/usr/bin/env python3
"""
Competitive Programming Portfolio & Automated Tracker Generator.
Scans LeetCode, GeeksforGeeks, InterviewBit, and core DSA folders,
enriches missing topic tags via cached GraphQL/REST metadata,
generates responsive SVG hero/platform/parameter cards + pie charts,
and writes an executive portfolio README.md.
"""

import hashlib
import html
import json
import math
import os
import re
import urllib.parse
import urllib.request

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCRIPTS_DIR = os.path.join(REPO_ROOT, ".github", "scripts")
ASSETS_DIR = os.path.join(REPO_ROOT, ".github", "assets")
CACHE_FILE = os.path.join(SCRIPTS_DIR, "topic_cache.json")
README_FILE = os.path.join(REPO_ROOT, "README.md")

REPO_NAME = "Competitive-Programming"

EXT_TO_LANG = {
    "java": "Java",
    "cpp": "C++",
    "cc": "C++",
    "cxx": "C++",
    "c": "C",
    "py": "Python",
    "js": "JavaScript",
    "ts": "TypeScript",
    "go": "Go",
    "rs": "Rust",
    "kt": "Kotlin",
}

PRIORITY_CATEGORIES = [
    ("Linked List", {"linked list", "doubly linked list", "floyd's cycle finding algorithm"}),
    ("Trees & Graphs", {
        "tree", "binary tree", "binary search tree", "graph", "graph theory",
        "depth-first search", "breadth-first search", "shortest path", "union-find",
        "trie", "topological sort"
    }),
    ("Dynamic Programming", {"dynamic programming", "memoization"}),
    ("Sliding Window", {"sliding window"}),
    ("Two Pointers", {"two pointers", "two-pointer-algorithm"}),
    ("Binary Search", {"binary search", "searching"}),
    ("Prefix Sum", {"prefix sum"}),
    ("Stack & Queue", {"stack", "monotonic stack", "queue", "monotonic queue", "bracket sequences"}),
    ("Heap / Priority Queue", {"heap (priority queue)", "heap", "priority queue", "quickselect"}),
    ("Recursion & Backtracking", {"backtracking", "recursion"}),
    ("Bit Manipulation", {"bit manipulation", "bit magic"}),
    ("Greedy", {"greedy"}),
    ("Matrix / 2D Arrays", {"matrix"}),
    ("Hashing", {"hash table", "hash", "counting", "stl"}),
    ("Sorting", {"sorting", "counting sort", "bucket sort", "radix sort"}),
    ("Strings", {
        "string", "strings", "string matching", "palindrome", "z algorithm",
        "knuth–morris–pratt algorithm", "boyer–moore string-search algorithm", "manacher"
    }),
    ("Math & Number Theory", {
        "math", "mathematics", "number theory", "modular arithmetic", "factorization",
        "prime number", "combinatorics", "geometry", "greatest common divisor",
        "euclidean algorithm", "least common multiple", "primality test", "sieve theory",
        "game theory", "nim game", "brainteaser", "minimax"
    }),
    ("Arrays", {"array", "arrays"}),
    ("Fundamentals & Design", {
        "design", "simulation", "data stream", "enumeration", "implementation",
        "constructive algo", "python-conditionals", "python-loops"
    }),
]

TOPIC_COLORS = {
    "Linked List": "#38bdf8",
    "Dynamic Programming": "#a78bfa",
    "Math & Number Theory": "#f472b6",
    "Hashing": "#fbbf24",
    "Sliding Window": "#34d399",
    "Strings": "#fb7185",
    "Arrays": "#60a5fa",
    "Recursion & Backtracking": "#c084fc",
    "Binary Search": "#2dd4bf",
    "Two Pointers": "#fb923c",
    "Heap / Priority Queue": "#facc15",
    "Prefix Sum": "#4ade80",
    "Stack & Queue": "#818cf8",
    "Trees & Graphs": "#22d3ee",
    "Matrix / 2D Arrays": "#f87171",
    "Sorting": "#94a3b8",
    "Bit Manipulation": "#e879f9",
    "Greedy": "#a3e635",
    "Fundamentals & Design": "#cbd5e1",
}

PARAM_SHORT_DESCRIPTIONS = {
    "Linked List": "Pointers, reversal, cycles & merging",
    "Dynamic Programming": "Memoization, tabulation & optimization",
    "Math & Number Theory": "Primes, GCD, combinatorics & parity",
    "Hashing": "Frequency maps, lookups & deduplication",
    "Sliding Window": "Fixed & variable window subarrays",
    "Strings": "Parsing, matching & palindromes",
    "Arrays": "Traversal, rotation & in-place ops",
    "Recursion & Backtracking": "Recursive calls & state search",
    "Binary Search": "Logarithmic bounds & rotated search",
    "Two Pointers": "Converging & fast-slow traversals",
    "Heap / Priority Queue": "Top-K elements, streams & min-heaps",
    "Prefix Sum": "Cumulative sums & range queries",
    "Stack & Queue": "LIFO/FIFO & monotonic structures",
    "Trees & Graphs": "DFS, BFS, Union-Find & shortest paths",
    "Matrix / 2D Arrays": "Grids, spirals & diagonal traversals",
    "Sorting": "Custom comparators & order statistics",
    "Bit Manipulation": "Bitwise masks, XOR & set bits",
    "Greedy": "Optimal local choices & intervals",
    "Fundamentals & Design": "Simulation, conditions & data design",
}


def esc(text):
    return html.escape(str(text), quote=True)


def encode_path(p):
    return urllib.parse.quote(p, safe="/#")


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def extract_gfg_slug(url):
    if not url:
        return ""
    clean = url.rstrip("/").split("?")[0].split("/")
    slug = clean[-2] if clean[-1] == "1" and len(clean) >= 2 else clean[-1]
    return slug.lower()


def load_cache():
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, dict):
                    data.setdefault("leetcode", {})
                    data.setdefault("gfg", {})
                    return data
        except Exception:
            pass
    return {"leetcode": {}, "gfg": {}}


def save_cache(cache):
    os.makedirs(os.path.dirname(CACHE_FILE), exist_ok=True)
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(cache, f, indent=2)
        f.write("\n")


def fetch_leetcode_meta(slug):
    try:
        payload = json.dumps({
            "query": "query($slug: String!) { question(titleSlug: $slug) { questionFrontendId title difficulty topicTags { name } } }",
            "variables": {"slug": slug},
        }).encode("utf-8")
        req = urllib.request.Request(
            "https://leetcode.com/graphql",
            data=payload,
            headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"},
        )
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        q = (data.get("data") or {}).get("question")
        if q:
            return {
                "frontendId": q.get("questionFrontendId"),
                "title": q.get("title"),
                "difficulty": q.get("difficulty"),
                "tags": [t["name"] for t in (q.get("topicTags") or [])],
            }
    except Exception:
        pass
    return None


def fetch_gfg_meta(slug):
    if not slug:
        return None
    try:
        req = urllib.request.Request(
            f"https://practiceapi.geeksforgeeks.org/api/latest/problems/{slug}/",
            headers={"User-Agent": "Mozilla/5.0"},
        )
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        res = data.get("results") or {}
        if res:
            return {
                "name": res.get("problem_name"),
                "difficulty": res.get("problem_level_text"),
                "tags": (res.get("tags") or {}).get("topic_tags") or [],
            }
    except Exception:
        pass
    return None


def normalize_difficulty(diff):
    if not diff:
        return "Medium"
    d = diff.strip().capitalize()
    if d in ("Easy", "Basic", "School"):
        return "Easy"
    if d == "Hard":
        return "Hard"
    return "Medium"


def classify_problem(tags_lower, title, slug):
    ts = f"{title} {slug}".lower()
    if "sliding-window" in ts or "sliding window" in ts:
        tags_lower.add("sliding window")
    if "binary-search" in ts or "first occurrence in sorted" in ts:
        tags_lower.add("binary search")
    if "bit" in ts and ("set bit" in ts or "bits" in ts):
        tags_lower.add("bit manipulation")
    if any(k in ts for k in ("odd or even", "divisors", "factorial", "prime", "digits")):
        tags_lower.add("mathematics")
    if any(k in ts for k in ("fibonacci", "recursion", "recursive")):
        tags_lower.add("recursion")
    if "tile a floor" in ts:
        tags_lower.add("dynamic programming")
    if "frequency of element" in ts:
        tags_lower.add("hash")
    if "decision making" in ts or "print gfg" in ts:
        tags_lower.add("implementation")

    if slug == "happy-number":
        return "Math & Number Theory"

    for cat, keys in PRIORITY_CATEGORIES:
        if tags_lower & keys:
            return cat
    return "Arrays"


def collect_languages(folder_path):
    langs = []
    for fn in sorted(os.listdir(folder_path)):
        if fn.startswith(".") or fn.lower() in ("readme.md", "metadata.json"):
            continue
        ext = fn.rsplit(".", 1)[-1].lower() if "." in fn else ""
        if ext in EXT_TO_LANG:
            langs.append(EXT_TO_LANG[ext])
    return langs


def scan_repository(cache):
    problems = []
    cache_dirty = False

    # 1. LeetCode
    lc_dir = os.path.join(REPO_ROOT, "leetcode")
    if os.path.isdir(lc_dir):
        for entry in sorted(os.listdir(lc_dir)):
            full_path = os.path.join(lc_dir, entry)
            if not os.path.isdir(full_path) or entry.startswith("."):
                continue

            m = re.match(r"^(\d+)-(.*)$", entry)
            slug = m.group(2).lower() if m else entry.lower()

            if slug not in cache["leetcode"]:
                fetched = fetch_leetcode_meta(slug)
                if fetched:
                    cache["leetcode"][slug] = fetched
                    cache_dirty = True

            cached = cache["leetcode"].get(slug, {})
            title = cached.get("title") or ""
            difficulty = cached.get("difficulty") or ""

            readme_path = os.path.join(full_path, "README.md")
            if os.path.exists(readme_path):
                try:
                    with open(readme_path, "r", encoding="utf-8", errors="ignore") as f:
                        c = f.read(2048)
                    if not title:
                        tm = re.search(r">([^<]+)</a>", c)
                        if tm:
                            cand = tm.group(1).strip()
                            if cand and not cand.isdigit():
                                title = cand
                    if not difficulty:
                        dm = re.search(r"Difficulty-([A-Za-z]+)", c) or re.search(r"alt=['\"]Difficulty:\s*([A-Za-z]+)['\"]", c)
                        if dm:
                            difficulty = dm.group(1)
                except Exception:
                    pass

            title = title or slug.replace("-", " ").title()
            difficulty = normalize_difficulty(difficulty)
            langs = collect_languages(full_path)
            tags_lower = {t.lower() for t in (cached.get("tags") or [])}
            category = classify_problem(tags_lower, title, slug)

            problems.append({
                "platform": "LeetCode",
                "title": title,
                "slug": slug,
                "path": os.path.relpath(full_path, REPO_ROOT),
                "url": f"https://leetcode.com/problems/{slug}/",
                "difficulty": difficulty,
                "languages": langs or ["Java"],
                "category": category,
            })

    # 2. GeeksforGeeks
    gfg_dir = os.path.join(REPO_ROOT, "Geeks For Geeks")
    if os.path.isdir(gfg_dir):
        for entry in sorted(os.listdir(gfg_dir)):
            full_path = os.path.join(gfg_dir, entry)
            if not os.path.isdir(full_path) or entry.startswith("."):
                continue

            title = entry
            url = ""
            difficulty = ""
            raw_tags = []

            meta_path = os.path.join(full_path, "metadata.json")
            if os.path.exists(meta_path):
                try:
                    with open(meta_path, "r", encoding="utf-8") as f:
                        mdata = json.load(f)
                    title = mdata.get("problemTitle", title)
                    url = mdata.get("problemUrl", "")
                    difficulty = mdata.get("difficulty", "")
                    raw_tags = mdata.get("tags") or []
                except Exception:
                    pass

            if not difficulty:
                readme_path = os.path.join(full_path, "README.md")
                if os.path.exists(readme_path):
                    try:
                        with open(readme_path, "r", encoding="utf-8", errors="ignore") as f:
                            dm = re.search(r"Difficulty:\s*([A-Za-z]+)", f.read(1024), re.I)
                            if dm:
                                difficulty = dm.group(1)
                    except Exception:
                        pass

            slug = extract_gfg_slug(url) or slugify(entry)
            if slug and slug not in cache["gfg"]:
                fetched = fetch_gfg_meta(slug)
                if fetched:
                    cache["gfg"][slug] = fetched
                    cache_dirty = True

            cached = cache["gfg"].get(slug, {})
            if not difficulty and cached.get("difficulty"):
                difficulty = cached["difficulty"]

            difficulty = normalize_difficulty(difficulty)
            langs = collect_languages(full_path)
            tags_lower = {t.strip().lower() for t in (cached.get("tags") or []) + raw_tags}
            category = classify_problem(tags_lower, title, slug)

            problems.append({
                "platform": "GeeksforGeeks",
                "title": title,
                "slug": slug,
                "path": os.path.relpath(full_path, REPO_ROOT),
                "url": url,
                "difficulty": difficulty,
                "languages": langs or ["Java"],
                "category": category,
            })

    # 3. InterviewBit
    ib_dir = os.path.join(REPO_ROOT, "InterviewBit")
    if os.path.isdir(ib_dir):
        for entry in sorted(os.listdir(ib_dir)):
            full_path = os.path.join(ib_dir, entry)
            if not os.path.isdir(full_path) or entry.startswith("."):
                continue

            title = entry
            url = ""
            difficulty = ""
            raw_tags = []

            meta_path = os.path.join(full_path, "metadata.json")
            if os.path.exists(meta_path):
                try:
                    with open(meta_path, "r", encoding="utf-8") as f:
                        mdata = json.load(f)
                    title = mdata.get("problemTitle", title)
                    url = mdata.get("problemUrl", "")
                    difficulty = mdata.get("difficulty", "")
                    raw_tags = mdata.get("tags") or []
                except Exception:
                    pass

            slug = extract_gfg_slug(url) or slugify(entry)
            difficulty = normalize_difficulty(difficulty)
            langs = collect_languages(full_path)
            tags_lower = {t.strip().lower() for t in raw_tags}
            category = classify_problem(tags_lower, title, slug)

            problems.append({
                "platform": "InterviewBit",
                "title": title,
                "slug": slug,
                "path": os.path.relpath(full_path, REPO_ROOT),
                "url": url,
                "difficulty": difficulty,
                "languages": langs or ["Java"],
                "category": category,
            })

    if cache_dirty:
        save_cache(cache)

    return problems


def scan_core_library():
    folders = [
        ("1.Data_Structure_Implementation", "Data Structure Implementations"),
        ("2.Data_Structures", "Data Structure Practice Sets"),
        ("3.Algorithms", "Core Algorithms"),
        ("4.Patterns", "Coding Patterns"),
        ("6.Notes", "Study Notes"),
    ]
    library = []
    for folder, label in folders:
        fpath = os.path.join(REPO_ROOT, folder)
        if not os.path.isdir(fpath):
            continue
        files = [fn for fn in sorted(os.listdir(fpath)) if not fn.startswith(".")]
        if files:
            library.append({
                "folder": folder,
                "label": label,
                "files": files,
            })
    return library


def write_svg(filename, svg_content):
    path = os.path.join(ASSETS_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg_content)
    return f".github/assets/{filename}"


def make_hero_svg(total_problems, total_files, total_patterns, total_langs):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="860" height="176" viewBox="0 0 860 176" fill="none">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="860" y2="176" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#0d1117"/>
      <stop offset="55%" stop-color="#131924"/>
      <stop offset="100%" stop-color="#0f172a"/>
    </linearGradient>
    <linearGradient id="topBar" x1="0" y1="0" x2="860" y2="0" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="50%" stop-color="#2ea44f"/>
      <stop offset="100%" stop-color="#ffa116"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="858" height="174" rx="14" fill="url(#bg)" stroke="#30363d" stroke-width="1.5"/>
  <path d="M15 1.5H845C852.456 1.5 858.5 7.54416 858.5 15V6H1.5V15C1.5 7.54416 7.54416 1.5 15 1.5Z" fill="url(#topBar)"/>

  <rect x="30" y="24" width="290" height="24" rx="12" fill="#1f2937" stroke="#374151" stroke-width="1"/>
  <circle cx="44" cy="36" r="4" fill="#34d399"/>
  <text x="55" y="40" fill="#e5e7eb" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="10.5" font-weight="700" letter-spacing="1.1">COMPETITIVE PROGRAMMING PORTFOLIO</text>

  <text x="32" y="114" fill="#ffffff" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="64" font-weight="800">{total_problems}</text>
  <text x="166" y="88" fill="#f3f4f6" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="21" font-weight="700">Total Questions Solved</text>
  <text x="166" y="112" fill="#9ca3af" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="13" font-weight="500">Synced across LeetCode, GeeksforGeeks &amp; InterviewBit</text>

  <text x="32" y="150" fill="#6b7280" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="11.5" font-weight="600">AUTO-TRACKED VIA LEETSYNC · GEEKSYNC · GITHUB ACTIONS</text>

  <!-- Right KPI summary chips -->
  <rect x="612" y="28" width="218" height="36" rx="8" fill="#161b22" stroke="#30363d" stroke-width="1"/>
  <text x="628" y="51" fill="#9ca3af" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="12" font-weight="600">Solution Files</text>
  <text x="814" y="52" text-anchor="end" fill="#38bdf8" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="16" font-weight="800">{total_files}</text>

  <rect x="612" y="72" width="218" height="36" rx="8" fill="#161b22" stroke="#30363d" stroke-width="1"/>
  <text x="628" y="95" fill="#9ca3af" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="12" font-weight="600">DSA Parameters</text>
  <text x="814" y="96" text-anchor="end" fill="#34d399" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="16" font-weight="800">{total_patterns}</text>

  <rect x="612" y="116" width="218" height="36" rx="8" fill="#161b22" stroke="#30363d" stroke-width="1"/>
  <text x="628" y="139" fill="#9ca3af" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="12" font-weight="600">Languages Used</text>
  <text x="814" y="140" text-anchor="end" fill="#ffa116" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="16" font-weight="800">{total_langs}</text>
</svg>'''


def make_platform_card_svg(name, count, total_all, diff_counts, accent, badge_bg, subtitle):
    pct = (count / total_all * 100.0) if total_all else 0.0
    bar_w = max(4, int(round(220 * pct / 100.0)))
    easy = diff_counts.get("Easy", 0)
    med = diff_counts.get("Medium", 0)
    hard = diff_counts.get("Hard", 0)

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="276" height="158" viewBox="0 0 276 158" fill="none">
  <rect x="1" y="1" width="274" height="156" rx="12" fill="#0d1117" stroke="#30363d" stroke-width="1.5"/>
  <rect x="1" y="1" width="274" height="5" rx="3" fill="{accent}"/>

  <rect x="18" y="18" width="144" height="22" rx="6" fill="{badge_bg}"/>
  <circle cx="30" cy="29" r="4" fill="{accent}"/>
  <text x="40" y="33" fill="#f3f4f6" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="11.5" font-weight="700">{esc(name.upper())}</text>

  <text x="256" y="33" text-anchor="end" fill="{accent}" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="12" font-weight="700">{pct:.1f}%</text>

  <text x="18" y="84" fill="#ffffff" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="46" font-weight="800">{count}</text>
  <text x="116" y="70" fill="#9ca3af" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="12" font-weight="600">Questions</text>
  <text x="116" y="85" fill="#6b7280" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="10.5">{esc(subtitle)}</text>

  <!-- Difficulty pills -->
  <rect x="18" y="102" width="74" height="22" rx="5" fill="#161b22" stroke="#26303d" stroke-width="1"/>
  <text x="55" y="117" text-anchor="middle" fill="#4ade80" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="10.5" font-weight="700">Easy {easy}</text>

  <rect x="100" y="102" width="76" height="22" rx="5" fill="#161b22" stroke="#26303d" stroke-width="1"/>
  <text x="138" y="117" text-anchor="middle" fill="#fbbf24" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="10.5" font-weight="700">Med {med}</text>

  <rect x="184" y="102" width="74" height="22" rx="5" fill="#161b22" stroke="#26303d" stroke-width="1"/>
  <text x="221" y="117" text-anchor="middle" fill="#f87171" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="10.5" font-weight="700">Hard {hard}</text>

  <!-- Share progress track -->
  <rect x="18" y="136" width="240" height="6" rx="3" fill="#1f2937"/>
  <rect x="18" y="136" width="{bar_w}" height="6" rx="3" fill="{accent}"/>
</svg>'''


def make_param_card_svg(name, count, total_all, color):
    pct = (count / total_all * 100.0) if total_all else 0.0
    bar_w = max(6, int(round(176 * min(100.0, pct * 3.0) / 100.0)))
    font_sz = "10.5" if len(name) > 21 else "11.5"
    display_name = name if len(name) <= 25 else name[:24] + "…"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="206" height="84" viewBox="0 0 206 84" fill="none">
  <rect x="1" y="1" width="204" height="82" rx="10" fill="#0d1117" stroke="#30363d" stroke-width="1.2"/>
  <rect x="1" y="12" width="4" height="60" rx="2" fill="{color}"/>

  <circle cx="19" cy="22" r="4" fill="{color}"/>
  <text x="29" y="26" fill="#e5e7eb" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="{font_sz}" font-weight="700">{esc(display_name)}</text>

  <text x="16" y="57" fill="#ffffff" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="25" font-weight="800">{count}</text>
  <text x="56" y="55" fill="#9ca3af" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="11" font-weight="500">problems</text>
  <text x="192" y="56" text-anchor="end" fill="{color}" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="11.5" font-weight="700">{pct:.1f}%</text>

  <rect x="15" y="68" width="176" height="4" rx="2" fill="#1f2937"/>
  <rect x="15" y="68" width="{bar_w}" height="4" rx="2" fill="{color}"/>
</svg>'''


def donut_slice_path(cx, cy, r_outer, r_inner, start_deg, end_deg):
    a1 = math.radians(start_deg)
    a2 = math.radians(end_deg)
    x1_out = cx + r_outer * math.cos(a1)
    y1_out = cy + r_outer * math.sin(a1)
    x2_out = cx + r_outer * math.cos(a2)
    y2_out = cy + r_outer * math.sin(a2)
    x1_in = cx + r_inner * math.cos(a2)
    y1_in = cy + r_inner * math.sin(a2)
    x2_in = cx + r_inner * math.cos(a1)
    y2_in = cy + r_inner * math.sin(a1)
    large_arc = 1 if (end_deg - start_deg) > 180.0 else 0
    return (
        f"M {x1_out:.2f} {y1_out:.2f} "
        f"A {r_outer} {r_outer} 0 {large_arc} 1 {x2_out:.2f} {y2_out:.2f} "
        f"L {x1_in:.2f} {y1_in:.2f} "
        f"A {r_inner} {r_inner} 0 {large_arc} 0 {x2_in:.2f} {y2_in:.2f} Z"
    )


def make_pie_chart_svg(title, subtitle, center_val, center_label, items):
    """
    items: list of (label, value, color)
    """
    total = sum(v for _, v, _ in items)
    cx, cy = 96, 174
    r_out, r_in = 70, 40

    slices_svg = []
    if total == 0:
        slices_svg.append(f'<circle cx="{cx}" cy="{cy}" r="{r_out}" fill="#1f2937"/>')
        slices_svg.append(f'<circle cx="{cx}" cy="{cy}" r="{r_in}" fill="#0d1117"/>')
    else:
        non_zero = [(lbl, val, col) for lbl, val, col in items if val > 0]
        if len(non_zero) == 1:
            lbl, val, col = non_zero[0]
            slices_svg.append(f'<circle cx="{cx}" cy="{cy}" r="{r_out}" fill="{col}"/>')
            slices_svg.append(f'<circle cx="{cx}" cy="{cy}" r="{r_in}" fill="#0d1117"/>')
        else:
            cur_angle = -90.0
            for lbl, val, col in non_zero:
                sweep = (val / total) * 360.0
                if sweep < 0.8:
                    sweep = 0.8
                end_angle = cur_angle + sweep
                if end_angle > 270.0:
                    end_angle = 270.0
                d = donut_slice_path(cx, cy, r_out, r_in, cur_angle, end_angle)
                slices_svg.append(f'<path d="{d}" fill="{col}" stroke="#0d1117" stroke-width="1.8"/>')
                cur_angle = end_angle

    legend_svg = []
    start_y = 92 if len(items) <= 5 else 78
    row_step = 32 if len(items) <= 5 else 25
    for idx, (lbl, val, col) in enumerate(items[:8]):
        y = start_y + idx * row_step
        pct = (val / total * 100.0) if total else 0.0
        short_lbl = lbl if len(lbl) <= 21 else lbl[:20] + "…"
        legend_svg.append(f'<circle cx="188" cy="{y}" r="4.8" fill="{col}"/>')
        legend_svg.append(
            f'<text x="199" y="{y + 4}" fill="#d1d5db" font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',Helvetica,Arial,sans-serif" font-size="11.2" font-weight="600">{esc(short_lbl)}</text>'
        )
        legend_svg.append(
            f'<text x="412" y="{y + 4}" text-anchor="end" fill="#ffffff" font-family="-apple-system,BlinkMacSystemFont,\'Segoe UI\',Helvetica,Arial,sans-serif" font-size="11.2" font-weight="700">{val} <tspan fill="#9ca3af" font-weight="500">({pct:.1f}%)</tspan></text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="430" height="292" viewBox="0 0 430 292" fill="none">
  <rect x="1" y="1" width="428" height="290" rx="12" fill="#0d1117" stroke="#30363d" stroke-width="1.4"/>
  <text x="20" y="30" fill="#ffffff" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="14.5" font-weight="700">{esc(title)}</text>
  <text x="20" y="48" fill="#8b949e" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="11">{esc(subtitle)}</text>
  <line x1="20" y1="58" x2="410" y2="58" stroke="#21262d" stroke-width="1"/>

  {"".join(slices_svg)}

  <text x="{cx}" y="{cy + 4}" text-anchor="middle" fill="#ffffff" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="22" font-weight="800">{esc(center_val)}</text>
  <text x="{cx}" y="{cy + 20}" text-anchor="middle" fill="#8b949e" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="9.5" font-weight="700" letter-spacing="0.8">{esc(center_label)}</text>

  {"".join(legend_svg)}
</svg>'''


def diff_badge(diff):
    if diff == "Easy":
        return "🟢 Easy"
    if diff == "Hard":
        return "🔴 Hard"
    return "🟡 Medium"


def main():
    cache = load_cache()
    problems = scan_repository(cache)
    core_lib = scan_core_library()

    total_problems = len(problems)

    # Platform aggregates
    plat_stats = {}
    for p in ("LeetCode", "GeeksforGeeks", "InterviewBit"):
        plat_stats[p] = {"count": 0, "Easy": 0, "Medium": 0, "Hard": 0, "items": []}

    diff_totals = {"Easy": 0, "Medium": 0, "Hard": 0}
    lang_file_counts = {}
    param_groups = {}

    for prob in problems:
        plat = prob["platform"]
        diff = prob["difficulty"]
        plat_stats[plat]["count"] += 1
        plat_stats[plat][diff] += 1
        plat_stats[plat]["items"].append(prob)

        diff_totals[diff] = diff_totals.get(diff, 0) + 1

        for lang in prob["languages"]:
            lang_file_counts[lang] = lang_file_counts.get(lang, 0) + 1

        cat = prob["category"]
        param_groups.setdefault(cat, []).append(prob)

    total_files = sum(lang_file_counts.values())
    total_langs = len(lang_file_counts)
    sorted_params = sorted(param_groups.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    total_patterns = len(sorted_params)

    # Clean old SVGs in .github/assets
    os.makedirs(ASSETS_DIR, exist_ok=True)
    for fn in os.listdir(ASSETS_DIR):
        if fn.endswith(".svg"):
            try:
                os.remove(os.path.join(ASSETS_DIR, fn))
            except Exception:
                pass

    # Content-based short hash for Camo cache-busting on GitHub
    sig_obj = {
        "total": total_problems,
        "files": total_files,
        "plats": {k: v["count"] for k, v in plat_stats.items()},
        "diffs": diff_totals,
        "langs": lang_file_counts,
        "params": [(k, len(v)) for k, v in sorted_params],
    }
    ver = hashlib.sha1(json.dumps(sig_obj, sort_keys=True).encode()).hexdigest()[:8]

    hero_src = write_svg(f"hero_total_{ver}.svg", make_hero_svg(total_problems, total_files, total_patterns, total_langs))

    lc_src = write_svg(
        f"platform_leetcode_{ver}.svg",
        make_platform_card_svg("LeetCode", plat_stats["LeetCode"]["count"], total_problems, plat_stats["LeetCode"], "#ffa116", "#2c2210", "Algorithms & Contests"),
    )
    gfg_src = write_svg(
        f"platform_gfg_{ver}.svg",
        make_platform_card_svg("GeeksforGeeks", plat_stats["GeeksforGeeks"]["count"], total_problems, plat_stats["GeeksforGeeks"], "#2f8d46", "#112819", "DSA Practice & GfG 160"),
    )
    ib_src = write_svg(
        f"platform_interviewbit_{ver}.svg",
        make_platform_card_svg("InterviewBit", plat_stats["InterviewBit"]["count"], total_problems, plat_stats["InterviewBit"], "#38bdf8", "#0f2537", "Interview Prep Tracks"),
    )

    param_cards = []
    for cat_name, items in sorted_params:
        c_slug = slugify(cat_name)
        color = TOPIC_COLORS.get(cat_name, "#60a5fa")
        card_src = write_svg(f"param_{c_slug}_{ver}.svg", make_param_card_svg(cat_name, len(items), total_problems, color))
        param_cards.append((cat_name, c_slug, len(items), card_src))

    # Build 4 Pie/Donut Charts
    chart_plat_src = write_svg(
        f"chart_platforms_{ver}.svg",
        make_pie_chart_svg(
            "Platform Distribution",
            "Share of solved questions across judges",
            str(total_problems),
            "QUESTIONS",
            [
                ("LeetCode", plat_stats["LeetCode"]["count"], "#ffa116"),
                ("GeeksforGeeks", plat_stats["GeeksforGeeks"]["count"], "#2f8d46"),
                ("InterviewBit", plat_stats["InterviewBit"]["count"], "#38bdf8"),
            ],
        ),
    )

    chart_diff_src = write_svg(
        f"chart_difficulty_{ver}.svg",
        make_pie_chart_svg(
            "Difficulty Breakdown",
            "Complexity spread across all solved problems",
            str(total_problems),
            "TOTAL",
            [
                ("Easy / Basic", diff_totals["Easy"], "#34d399"),
                ("Medium", diff_totals["Medium"], "#fbbf24"),
                ("Hard", diff_totals["Hard"], "#f87171"),
            ],
        ),
    )

    lang_palette = {
        "Java": "#f97316",
        "C++": "#38bdf8",
        "C": "#94a3b8",
        "JavaScript": "#facc15",
        "Python": "#34d399",
        "TypeScript": "#60a5fa",
        "Go": "#22d3ee",
    }
    sorted_langs = sorted(lang_file_counts.items(), key=lambda kv: (-kv[1], kv[0]))
    chart_lang_items = [(lng, cnt, lang_palette.get(lng, "#a78bfa")) for lng, cnt in sorted_langs]
    chart_lang_src = write_svg(
        f"chart_languages_{ver}.svg",
        make_pie_chart_svg(
            "Language Distribution",
            "Accepted solution implementations by language",
            str(total_files),
            "FILES",
            chart_lang_items,
        ),
    )

    top_7 = sorted_params[:7]
    rest_count = sum(len(v) for _, v in sorted_params[7:])
    chart_topic_items = [(name, len(items), TOPIC_COLORS.get(name, "#60a5fa")) for name, items in top_7]
    if rest_count > 0:
        chart_topic_items.append(("Other Patterns", rest_count, "#64748b"))

    chart_topics_src = write_svg(
        f"chart_topics_{ver}.svg",
        make_pie_chart_svg(
            "Programming Parameters",
            "Top algorithmic paradigms & data structures",
            str(total_patterns),
            "PATTERNS",
            chart_topic_items,
        ),
    )

    # Assemble README.md
    lines = []
    lines.append(f'<div align="center">')
    lines.append("")
    lines.append(f"# ⚡ {REPO_NAME}")
    lines.append("")
    lines.append(f'<img src="{hero_src}" alt="Total Questions Solved: {total_problems}" width="100%" />')
    lines.append("")
    lines.append("</div>")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 🏆 Platform Highlights")
    lines.append("")
    lines.append('<p align="center">')
    lines.append(f'  <a href="#platform-leetcode"><img src="{lc_src}" alt="LeetCode: {plat_stats["LeetCode"]["count"]}" width="276" /></a>')
    lines.append(f'  <a href="#platform-geeksforgeeks"><img src="{gfg_src}" alt="GeeksforGeeks: {plat_stats["GeeksforGeeks"]["count"]}" width="276" /></a>')
    lines.append(f'  <a href="#platform-interviewbit"><img src="{ib_src}" alt="InterviewBit: {plat_stats["InterviewBit"]["count"]}" width="276" /></a>')
    lines.append("</p>")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 🧩 Classification by Programming Parameters")
    lines.append("")
    lines.append("> Programs grouped by primary algorithmic paradigm & data structure. Click any card to inspect its solved problems.")
    lines.append("")
    lines.append('<p align="center">')
    for cat_name, c_slug, cnt, card_src in param_cards:
        lines.append(f'  <a href="#topic-{c_slug}"><img src="{card_src}" alt="{esc(cat_name)}: {cnt}" width="206" /></a>')
    lines.append("</p>")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 📊 Visual Portfolio Analytics")
    lines.append("")
    lines.append('<p align="center">')
    lines.append(f'  <img src="{chart_plat_src}" alt="Platform Distribution Pie Chart" width="430" />')
    lines.append(f'  <img src="{chart_diff_src}" alt="Difficulty Breakdown Pie Chart" width="430" />')
    lines.append("</p>")
    lines.append('<p align="center">')
    lines.append(f'  <img src="{chart_lang_src}" alt="Language Distribution Pie Chart" width="430" />')
    lines.append(f'  <img src="{chart_topics_src}" alt="Programming Parameters Pie Chart" width="430" />')
    lines.append("</p>")
    lines.append("")

    if core_lib:
        lines.append("---")
        lines.append("")
        lines.append("## 🧱 Core Implementations, Patterns & Notes")
        lines.append("")
        lines.append("<details>")
        lines.append(f"<summary><b>Browse Core DSA Modules ({sum(len(c['files']) for c in core_lib)} Reference Files)</b></summary>")
        lines.append("")
        for c in core_lib:
            lines.append(f"### 📂 {c['label']} (`{c['folder']}/`)")
            for fn in c["files"]:
                enc = encode_path(f"{c['folder']}/{fn}")
                lines.append(f"- [{fn}]({enc})")
            lines.append("")
        lines.append("</details>")
        lines.append("")

    lines.append("---")
    lines.append("")
    lines.append("## 📚 Problem Explorer by Programming Parameter")
    lines.append("")
    for cat_name, items in sorted_params:
        c_slug = slugify(cat_name)
        desc = PARAM_SHORT_DESCRIPTIONS.get(cat_name, "")
        lines.append(f'<details id="topic-{c_slug}">')
        lines.append(f"<summary><b>{cat_name}</b> — <code>{len(items)}</code> solved <sub>({desc})</sub></summary>")
        lines.append("")
        lines.append("| # | Platform | Problem | Difficulty | Languages | Solution |")
        lines.append("| :---: | :---: | :--- | :---: | :---: | :--- |")
        for idx, prob in enumerate(sorted(items, key=lambda x: (x["platform"], x["title"].lower())), 1):
            p_link = f"[{prob['title']}]({prob['url']})" if prob["url"] else prob["title"]
            langs_str = ", ".join(prob["languages"])
            sol_link = f"[Code]({encode_path(prob['path'])})"
            lines.append(f"| {idx} | **{prob['platform']}** | {p_link} | {diff_badge(prob['difficulty'])} | `{langs_str}` | {sol_link} |")
        lines.append("")
        lines.append("</details>")
        lines.append("")

    lines.append("---")
    lines.append("")
    lines.append("## 🌐 Problem Explorer by Platform")
    lines.append("")
    for plat in ("LeetCode", "GeeksforGeeks", "InterviewBit"):
        items = plat_stats[plat]["items"]
        p_slug = slugify(plat)
        lines.append(f'<details id="platform-{p_slug}">')
        lines.append(f"<summary><b>{plat}</b> — <code>{len(items)}</code> solved (Easy: {plat_stats[plat]['Easy']} · Medium: {plat_stats[plat]['Medium']} · Hard: {plat_stats[plat]['Hard']})</summary>")
        lines.append("")
        lines.append("| # | Problem | Parameter | Difficulty | Languages | Solution |")
        lines.append("| :---: | :--- | :--- | :---: | :---: | :--- |")
        for idx, prob in enumerate(sorted(items, key=lambda x: x["title"].lower()), 1):
            p_link = f"[{prob['title']}]({prob['url']})" if prob["url"] else prob["title"]
            langs_str = ", ".join(prob["languages"])
            sol_link = f"[Code]({encode_path(prob['path'])})"
            lines.append(f"| {idx} | {p_link} | {prob['category']} | {diff_badge(prob['difficulty'])} | `{langs_str}` | {sol_link} |")
        lines.append("")
        lines.append("</details>")
        lines.append("")

    with open(README_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(
        f"Updated portfolio README.md: {total_problems} problems ({total_files} files) "
        f"across {total_patterns} parameters and {total_langs} languages."
    )


if __name__ == "__main__":
    main()
