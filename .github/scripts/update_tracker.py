#!/usr/bin/env python3
import os
import json
import re
import urllib.parse

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCRIPTS_DIR = os.path.join(REPO_ROOT, ".github", "scripts")
DATA_FILE = os.path.join(SCRIPTS_DIR, "apna_college_375.json")
README_FILE = os.path.join(REPO_ROOT, "README.md")

def normalize_text(text):
    if not text:
        return ""
    words = re.findall(r"[a-z0-9]+", text.lower())
    stopwords = {"the", "a", "an", "in", "of", "to", "for", "with", "and", "or", "on", "at", "from", "by", "given", "using", "problem"}
    filtered = [w for w in words if w not in stopwords]
    return "".join(filtered) if filtered else "".join(words)

def get_core_tokens(text):
    if not text:
        return set()
    words = re.findall(r"[a-z0-9]+", text.lower())
    filler = {
        "the", "a", "an", "in", "of", "to", "for", "with", "and", "or", "on", "at", 
        "from", "by", "given", "using", "problem", "write", "program", "function", 
        "check", "whether", "numbers", "represented", "find", "determine", "set", 
        "solution", "practice", "all", "is", "be", "as"
    }
    return set(w for w in words if w not in filler and len(w) > 1)

def extract_slug(url):
    if not url:
        return ""
    clean = url.rstrip("/").split("?")[0]
    parts = clean.split("/")
    slug = parts[-2] if parts[-1] == "1" and len(parts) >= 2 else parts[-1]
    return re.sub(r"\d+$", "", slug).strip("-").lower()

def get_progress_bar(percent, width=25):
    filled = int(round(width * percent / 100))
    return "█" * filled + "░" * (width - filled)

def encode_path(p):
    return urllib.parse.quote(p, safe="/#")

def format_difficulty(diff):
    if not diff:
        return "-"
    d = diff.strip().capitalize()
    if d == "Easy":
        return "🟢&nbsp;Easy"
    elif d == "Medium":
        return "🟡&nbsp;Medium"
    elif d == "Hard":
        return "🔴&nbsp;Hard"
    elif d in ["Basic", "School"]:
        return f"🟢&nbsp;{d}"
    return d

def generate_total_solved_svg(count, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="180" height="100" viewBox="0 0 180 100" fill="none">
  <rect x="0.5" y="0.5" width="179" height="99" rx="8" fill="#181717" stroke="#2ea44f" stroke-width="1.5"/>
  <path d="M1 8C1 4.13401 4.13401 1 8 1H172C175.866 1 179 4.13401 179 8V32H1V8Z" fill="#181717"/>
  <g transform="translate(16, 7.5) scale(0.65)">
    <path fill="#ffffff" fill-rule="evenodd" clip-rule="evenodd" d="M12 2C6.477 2 2 6.484 2 12.017c0 4.425 2.865 8.18 6.839 9.504.5.092.682-.217.682-.483 0-.237-.008-.868-.013-1.703-2.782.605-3.369-1.343-3.369-1.343-.454-1.158-1.11-1.466-1.11-1.466-.908-.62.069-.608.069-.608 1.003.07 1.53 1.032 1.53 1.032.892 1.53 2.341 1.088 2.91.832.092-.647.35-1.088.636-1.338-2.22-.253-4.555-1.113-4.555-4.951 0-1.093.39-1.988 1.029-2.688-.103-.253-.446-1.272.098-2.65 0 0 .84-.27 2.75 1.026A9.564 9.564 0 0112 6.844c.85.004 1.705.115 2.504.337 1.909-1.296 2.747-1.027 2.747-1.027.546 1.379.202 2.398.1 2.651.64.7 1.028 1.595 1.028 2.688 0 3.848-2.339 4.695-4.566 4.943.359.309.678.92.678 1.855 0 1.338-.012 2.419-.012 2.747 0 .268.18.58.688.482A10.019 10.019 0 0022 12.017C22 6.484 17.522 2 12 2z"/>
  </g>
  <text x="42" y="22" fill="#ffffff" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="11" font-weight="700" letter-spacing="1.2">TOTAL SOLVED</text>
  <path d="M1 32H179V92C179 95.866 175.866 99 172 99H8C4.13401 99 1 95.866 1 92V32Z" fill="#2ea44f"/>
  <text x="90" y="68" text-anchor="middle" fill="#ffffff" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="34" font-weight="800">{count}</text>
  <text x="90" y="87" text-anchor="middle" fill="#e6ffed" font-family="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif" font-size="10.5" font-weight="700" letter-spacing="2">PROBLEMS</text>
</svg>'''
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(svg)

def scan_solved_problems():
    solved = []
    
    # 1. LeetCode directory
    lc_dir = os.path.join(REPO_ROOT, "leetcode")
    if os.path.isdir(lc_dir):
        for entry in sorted(os.listdir(lc_dir)):
            full_path = os.path.join(lc_dir, entry)
            if not os.path.isdir(full_path) or entry.startswith("."):
                continue
            
            # Format: <id>-<slug> e.g. 53-maximum-subarray
            m = re.match(r"^(\d+)-(.*)$", entry)
            slug = m.group(2).lower() if m else entry.lower()
            title = ""
            difficulty = ""
            readme_path = os.path.join(full_path, "README.md")
            if os.path.exists(readme_path):
                try:
                    with open(readme_path, "r", encoding="utf-8", errors="ignore") as f:
                        c = f.read(2048)
                        tm = re.search(r">([^<]+)</a>", c)
                        if tm:
                            cand_title = tm.group(1).strip()
                            if cand_title and not cand_title.isdigit():
                                title = cand_title
                        dm = re.search(r"Difficulty-([A-Za-z]+)", c)
                        if not dm:
                            dm = re.search(r"alt=['\"]Difficulty:\s*([A-Za-z]+)['\"]", c)
                        if dm:
                            difficulty = dm.group(1).capitalize()
                except Exception:
                    pass
            
            rel_path = os.path.relpath(full_path, REPO_ROOT)
            solved.append({
                "source": "LeetCode",
                "folder": entry,
                "path": rel_path,
                "slug": slug,
                "title": title or slug.replace("-", " ").title(),
                "url": f"https://leetcode.com/problems/{slug}/",
                "difficulty": difficulty
            })
            
    # 2. Geeks For Geeks directory
    gfg_dir = os.path.join(REPO_ROOT, "Geeks For Geeks")
    if os.path.isdir(gfg_dir):
        for entry in sorted(os.listdir(gfg_dir)):
            full_path = os.path.join(gfg_dir, entry)
            if not os.path.isdir(full_path) or entry.startswith("."):
                continue
            
            title = entry
            url = ""
            difficulty = ""
            meta_path = os.path.join(full_path, "metadata.json")
            if os.path.exists(meta_path):
                try:
                    with open(meta_path, "r", encoding="utf-8") as f:
                        mdata = json.load(f)
                        title = mdata.get("problemTitle", title)
                        url = mdata.get("problemUrl", "")
                        difficulty = mdata.get("difficulty", "")
                except Exception:
                    pass
                    
            if not difficulty:
                readme_path = os.path.join(full_path, "README.md")
                if os.path.exists(readme_path):
                    try:
                        with open(readme_path, "r", encoding="utf-8", errors="ignore") as f:
                            dm = re.search(r"Difficulty:\s*([A-Za-z]+)", f.read(1024), re.I)
                            if dm:
                                difficulty = dm.group(1).capitalize()
                    except Exception:
                        pass

            slug = extract_slug(url) if url else re.sub(r"[^a-zA-Z0-9]+", "-", entry.lower()).strip("-")
            rel_path = os.path.relpath(full_path, REPO_ROOT)
            solved.append({
                "source": "GFG",
                "folder": entry,
                "path": rel_path,
                "slug": slug,
                "title": title,
                "url": url,
                "difficulty": difficulty
            })

    # 3. InterviewBit directory
    ib_dir = os.path.join(REPO_ROOT, "InterviewBit")
    if os.path.isdir(ib_dir):
        for entry in sorted(os.listdir(ib_dir)):
            full_path = os.path.join(ib_dir, entry)
            if not os.path.isdir(full_path) or entry.startswith("."):
                continue
            
            title = entry
            url = ""
            difficulty = ""
            meta_path = os.path.join(full_path, "metadata.json")
            if os.path.exists(meta_path):
                try:
                    with open(meta_path, "r", encoding="utf-8") as f:
                        mdata = json.load(f)
                        title = mdata.get("problemTitle", title)
                        url = mdata.get("problemUrl", "")
                        difficulty = mdata.get("difficulty", "")
                except Exception:
                    pass
                    
            if not difficulty:
                readme_path = os.path.join(full_path, "README.md")
                if os.path.exists(readme_path):
                    try:
                        with open(readme_path, "r", encoding="utf-8", errors="ignore") as f:
                            dm = re.search(r"Difficulty:\s*([A-Za-z]+)", f.read(1024), re.I)
                            if dm:
                                difficulty = dm.group(1).capitalize()
                    except Exception:
                        pass

            slug = extract_slug(url) if url else re.sub(r"[^a-zA-Z0-9]+", "-", entry.lower()).strip("-")
            rel_path = os.path.relpath(full_path, REPO_ROOT)
            solved.append({
                "source": "InterviewBit",
                "folder": entry,
                "path": rel_path,
                "slug": slug,
                "title": title,
                "url": url,
                "difficulty": difficulty
            })

    return solved

def main():
    if not os.path.exists(DATA_FILE):
        print(f"Error: {DATA_FILE} not found.")
        return

    with open(DATA_FILE, "r", encoding="utf-8") as f:
        questions = json.load(f)

    solved_items = scan_solved_problems()
    
    # Matching
    matched_questions = {}  # q_id -> list of solved_items
    used_solved_paths = set()

    for q in questions:
        q_id = q["id"]
        q_slug = extract_slug(q["url"])
        q_norm = normalize_text(q["name"])
        q_slug_norm = normalize_text(q_slug)
        
        target_slugs = set(q.get("aliases", []))
        if q_slug:
            target_slugs.add(q_slug)
            target_slugs.add(q_slug_norm)
            
        matches = []
        for s in solved_items:
            s_norm_title = normalize_text(s["title"])
            s_norm_slug = normalize_text(s["slug"])
            
            # Check slug / alias match
            if s["slug"] in target_slugs or s_norm_slug in target_slugs:
                matches.append(s)
                used_solved_paths.add(s["path"])
                continue
                
            # Check normalized title match
            if q_norm and (q_norm == s_norm_title or q_norm == s_norm_slug):
                matches.append(s)
                used_solved_paths.add(s["path"])
                continue
                
            # Check normalized slug with normalized title
            if q_slug_norm and (q_slug_norm == s_norm_title or q_slug_norm == s_norm_slug):
                matches.append(s)
                used_solved_paths.add(s["path"])
                continue

        if matches:
            matched_questions[q_id] = matches

    # Pass 2: Intelligent Core Token Matching for remaining unmatched problems
    # (Handles GFG articles vs practice titles where filler words like 'numbers represented' are omitted)
    remaining_solved = [s for s in solved_items if s["path"] not in used_solved_paths]
    for s in remaining_solved:
        s_core = get_core_tokens(s["title"]) | get_core_tokens(s["slug"].replace("-", " "))
        if len(s_core) < 2:
            continue
            
        best_match_id = None
        best_score = 0.0
        
        for q in questions:
            if q["id"] in matched_questions:
                continue
            q_slug = extract_slug(q["url"])
            q_core = get_core_tokens(q["name"]) | get_core_tokens(q_slug.replace("-", " "))
            for a in q.get("aliases", []):
                q_core |= get_core_tokens(a.replace("-", " "))
                
            if not q_core:
                continue
                
            overlap = s_core & q_core
            if not overlap:
                continue
                
            # Exact core token match
            if s_core == q_core:
                best_match_id = q["id"]
                break
                
            # High subset overlap match (all solved core tokens are in question, with >=3 overlapping words)
            if len(overlap) >= 3 and overlap == s_core:
                jaccard = len(overlap) / len(s_core | q_core)
                if jaccard > best_score and jaccard >= 0.5:
                    best_score = jaccard
                    best_match_id = q["id"]

        if best_match_id:
            matched_questions.setdefault(best_match_id, []).append(s)
            used_solved_paths.add(s["path"])

    total_q = len(questions)
    total_solved = len(matched_questions)
    overall_percent = (total_solved / total_q * 100) if total_q else 0.0

    # Additional Solved Questions
    extra_solved = [s for s in solved_items if s["path"] not in used_solved_paths]
    total_all_solved = len(solved_items)

    # Group by Topic
    topics = {}
    for q in questions:
        t = q["topic"]
        if t not in topics:
            topics[t] = []
        topics[t].append(q)

    # Generate Total Solved SVG Badge (canonical + versioned for instant cache-busting)
    assets_dir = os.path.join(REPO_ROOT, ".github", "assets")
    os.makedirs(assets_dir, exist_ok=True)
    for fname in os.listdir(assets_dir):
        if fname.startswith("total_solved_") and fname.endswith(".svg"):
            try:
                os.remove(os.path.join(assets_dir, fname))
            except Exception:
                pass

    canonical_svg = os.path.join(assets_dir, "total_solved.svg")
    generate_total_solved_svg(total_all_solved, canonical_svg)

    versioned_filename = f"total_solved_{total_all_solved}.svg"
    versioned_svg = os.path.join(assets_dir, versioned_filename)
    generate_total_solved_svg(total_all_solved, versioned_svg)

    # Build README Markdown
    lines = []
    lines.append("# 🎯 DSA Tracker - Apna College Sheet (375 Questions)")
    lines.append("")
    lines.append("> Automated progress tracking for **DSA by Shradha Didi & Aman Bhaiya (Apna College)**.")
    lines.append("> Automatically synced via **LeetSync** (`leetcode/`), **GeekSync** (`Geeks For Geeks/`), and **GitHub Actions**.")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 📊 Overall Progress Summary")
    lines.append("")
    lines.append("<table>")
    lines.append("  <thead>")
    lines.append("    <tr>")
    lines.append('      <th align="left">Metric</th>')
    lines.append('      <th align="center">Solved</th>')
    lines.append('      <th align="center">Total</th>')
    lines.append('      <th align="left">Progress</th>')
    lines.append('      <th align="center">🔥 Total Problems Solved</th>')
    lines.append("    </tr>")
    lines.append("  </thead>")
    lines.append("  <tbody>")
    lines.append("    <tr>")
    lines.append("      <td><b>🎯 Apna College Sheet</b></td>")
    lines.append(f'      <td align="center"><code>{total_solved}</code></td>')
    lines.append(f'      <td align="center"><code>{total_q}</code></td>')
    lines.append(f'      <td><code>{get_progress_bar(overall_percent, 18)}</code> <b>{overall_percent:.1f}%</b></td>')
    lines.append('      <td rowspan="3" align="center" valign="middle">')
    lines.append('        <a href="#-topic-summary">')
    lines.append(f'          <img src=".github/assets/{versioned_filename}" alt="Total Solved: {total_all_solved} Problems" width="165" />')
    lines.append('        </a>')
    lines.append('      </td>')
    lines.append("    </tr>")
    lines.append("    <tr>")
    lines.append("      <td><b>🌟 Outside Sheet Problems</b></td>")
    lines.append(f'      <td align="center"><code>{len(extra_solved)}</code></td>')
    lines.append('      <td align="center">-</td>')
    lines.append(f'      <td><code>{get_progress_bar(100, 18)}</code> <b>Tracked</b></td>')
    lines.append("    </tr>")
    lines.append("    <tr>")
    lines.append("      <td><b>🔥 Total Solved in Repo</b></td>")
    lines.append(f'      <td align="center"><code>{total_all_solved}</code></td>')
    lines.append('      <td align="center">-</td>')
    lines.append('      <td><b>All Platforms</b></td>')
    lines.append("    </tr>")
    lines.append("  </tbody>")
    lines.append("</table>")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 📑 Topic Summary")
    lines.append("")
    lines.append("| Topic | Solved | Total | Progress | Link |")
    lines.append("| :--- | :---: | :---: | :--- | :---: |")

    for t_name, t_questions in topics.items():
        t_solved = sum(1 for q in t_questions if q["id"] in matched_questions)
        t_total = len(t_questions)
        t_percent = (t_solved / t_total * 100) if t_total else 0.0
        anchor = re.sub(r"[^a-z0-9]+", "-", t_name.lower()).strip("-")
        lines.append(f"| **{t_name}** | `{t_solved}` | `{t_total}` | `{get_progress_bar(t_percent, 15)}` {t_percent:.1f}% | [View](#{anchor}) |")

    lines.append("")
    lines.append("---")
    lines.append("")

    # Outside Sheet Problems (collapsed by default)
    if extra_solved:
        lines.append('<details id="additional-solved">')
        lines.append(f"<summary><h3>🌟 Outside Sheet Problems ({len(extra_solved)} Extra Solved)</h3></summary>")
        lines.append("")
        lines.append(f"> Additional {len(extra_solved)} Problems Solved on LeetCode/GFG outside the Apna College sheet.")
        lines.append("")
        lines.append("| # | Platform | Problem | &nbsp;Difficulty&nbsp; | Solution |")
        lines.append("| :---: | :---: | :--- | :---: | :--- |")
        for idx, s in enumerate(extra_solved, 1):
            enc_path = encode_path(s["path"])
            prob_link = f"[{s['title']}]({s['url']})" if s["url"] else s["title"]
            diff_badge = format_difficulty(s.get("difficulty", ""))
            lines.append(f"| {idx} | **{s['source']}** | {prob_link} | {diff_badge} | [Solution]({enc_path}) |")
        lines.append("")
        lines.append("[⬆ Back to Summary](#-topic-summary)")
        lines.append("")
        lines.append("</details>")
        lines.append("")
        lines.append("---")
        lines.append("")

    # Apna College Sheet Questions by Topic (collapsed by default)
    lines.append("## 📚 Apna College Sheet Questions by Topic")
    lines.append("")

    for t_name, t_questions in topics.items():
        t_solved = sum(1 for q in t_questions if q["id"] in matched_questions)
        t_total = len(t_questions)
        t_percent = (t_solved / t_total * 100) if t_total else 0.0
        anchor = re.sub(r"[^a-z0-9]+", "-", t_name.lower()).strip("-")
        
        lines.append(f'<details id="{anchor}">')
        lines.append(f"<summary><h3>📁 {t_name} — {t_solved}/{t_total} Solved ({t_percent:.1f}%)</h3></summary>")
        lines.append("")
        lines.append("| Status | # | Problem | Companies | Notes / Remarks | Solution |")
        lines.append("| :---: | :---: | :--- | :--- | :--- | :--- |")

        for q in t_questions:
            q_id = q["id"]
            is_solved = q_id in matched_questions
            status = "✅" if is_solved else "⬜"
            
            # Problem link
            if q["url"]:
                problem_link = f"[{q['name']}]({q['url']})"
            else:
                problem_link = q["name"]
                
            companies = q["companies"].replace("|", "/") if q["companies"] else "-"
            remarks = q["remarks"].replace("|", "/") if q["remarks"] else "-"
            
            # Solution link(s)
            if is_solved:
                sol_links = []
                for s in matched_questions[q_id]:
                    enc_path = encode_path(s["path"])
                    label = "LeetCode" if s["source"] == "LeetCode" else ("InterviewBit" if s["source"] == "InterviewBit" else "GFG")
                    sol_links.append(f"[{label}]({enc_path})")
                solution_str = " \\| ".join(sol_links)
            else:
                solution_str = "-"

            lines.append(f"| {status} | {q_id} | {problem_link} | {companies} | {remarks} | {solution_str} |")

        lines.append("")
        lines.append("[⬆ Back to Summary](#-topic-summary)")
        lines.append("")
        lines.append("</details>")
        lines.append("")

    with open(README_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"Updated README.md: {total_solved}/{total_q} Apna College questions tracked. {len(extra_solved)} additional solved.")

if __name__ == "__main__":
    main()
