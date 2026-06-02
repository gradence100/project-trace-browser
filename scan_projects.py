#!/usr/bin/env python3
"""Scan projects/ for TRACE.md and generate an HTML trace index."""
import os as _os, re as _re, json as _json, html as _html

PDIR = _os.path.join(_os.path.dirname(__file__), "..")
OHTML = _os.path.join(_os.path.dirname(__file__), "index.html")
OJSON = _os.path.join(_os.path.dirname(__file__), "trace-index.json")

def parse_trace(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    info = {"path": _os.path.relpath(path, PDIR), "raw": text}
    for k, p in [("name", r"^#\s*项目名[：:]+(.+)$"),
                 ("status", r"^-\s*当前状态[：:]+(.+)$"),
                 ("desc", r"^-\s*一句话简介[：:]+(.+)$")]:
        m = _re.search(p, text, _re.M)
        info[k] = m.group(1).strip() if m else ""
    # Parse structured sections: task_source, key_dialogues, verification_points, file_changes
    sec_headers = {
        "## 任务来源": "task_source",
        "## 关键对话线索": "key_dialogues",
        "## 关键验证点": "verification_points",
        "## 文件变更时间线": "file_changes",
    }
    ins_sec, current_section = False, None
    for line in text.splitlines():
        if line in sec_headers:
            ins_sec = True
            current_section = sec_headers[line]
            continue
        if line.startswith("## "):
            ins_sec = False
            current_section = None
        if ins_sec and current_section and line.strip():
            info.setdefault(current_section, []).append(line.strip())
    # Parse initiators and participants
    for sk, hd in [("initiators", "发起人"), ("participants", "参与居民")]:
        items, ins = [], False
        for line in text.splitlines():
            if line.startswith("## " + hd):
                ins = True; continue
            if line.startswith("## "):
                ins = False
            if ins:
                m2 = _re.match(r"^\s*-\s*(.+?)\(([a-z-]+)\)", line)
                if m2:
                    item = {"name": m2.group(1).strip(), "id": m2.group(2)}
                    if sk == "participants" and "—" in line:
                        item["desc"] = line.split("—", 1)[1].strip()
                    items.append(item)
        info[sk] = items
    return info

def esc(s):
    return _html.escape(s)

def badge(s):
    cs = {"idea": "#9ca3af", "in-progress": "#f59e0b", "done": "#10b981",
          "published": "#3b82f6", "published-ready": "#8b5cf6", "archived": "#6b7280"}
    return f'<span style="background:{cs.get(s, "#9ca3af")};color:#fff;padding:2px 10px;border-radius:12px;font-size:12px">{s}</span>'

def main():
    projects = []
    for e in sorted(_os.listdir(PDIR)):
        d = _os.path.join(PDIR, e)
        tp = _os.path.join(d, "TRACE.md")
        if _os.path.isdir(d) and _os.path.isfile(tp):
            projects.append(parse_trace(tp))
    projects.sort(key=lambda x: x.get("name", ""))
    with open(OJSON, "w", encoding="utf-8") as f:
        _json.dump(projects, f, ensure_ascii=False, indent=2)
    cards = []
    for p in projects:
        init_str = ", ".join(f'{i["name"]}({i["id"]})' for i in p.get("initiators", []))
        part_lines = []
        for pp in p.get("participants", []):
            l = f'{pp["name"]}({pp["id"]})'
            if pp.get("desc"):
                l += " — " + esc(pp["desc"])
            part_lines.append(l)
        pstr = "<br>".join(part_lines)
        raw = esc(p.get("raw", ""))
        nm = esc(p.get("name", "?"))
        st = p.get("status", "")
        pa = esc(p.get("path", ""))
        dc = esc(p.get("desc", ""))
        card_html = (
            '<div class="p" onclick="toggle(event)">' 
            '<div class="h"><div class="t">' + nm + '</div>' 
            '<div class="m">' + badge(st) + ' ' + pa + '</div></div>' 
            '<div class="d">' + dc + '</div>' 
            '<div class="dt">' 
            '<div class="s"><b>发起人</b><br>' + (init_str or "—") + '</div>' 
            '<div class="s"><b>参与居民</b><br>' + (pstr or "—") + '</div>' 
            '<div class="s"><b>完整TRACE.md</b><pre>' + raw + '</pre></div>' 
            '</div></div>'
        )
        cards.append(card_html)
    css = (
        '*{margin:0;padding:0;box-sizing:border-box}'
        'body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;'
        'background:#f5f5f0;color:#333;padding:20px}'
        'h1{font-size:24px;margin-bottom:6px}'
        '.sub{color:#666;font-size:14px;margin-bottom:12px}'
        '.intro-block{background:#fff;border-left:4px solid #3b82f6;border-radius:8px;padding:16px 20px;margin-bottom:24px;box-shadow:0 1px 3px rgba(0,0,0,.08)}'
        '.intro-block p{margin:0 0 10px 0;font-size:15px;line-height:1.6}'
        '.intro-block p:last-child{margin-bottom:0}'
        '.p{background:#fff;border-radius:8px;padding:16px 20px;margin-bottom:12px;'
        'box-shadow:0 1px 3px rgba(0,0,0,.08);cursor:pointer}'
        '.p:hover{box-shadow:0 2px 8px rgba(0,0,0,.12)}'
        '.h{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;flex-wrap:wrap}'
        '.t{font-size:18px;font-weight:600}'
        '.m{font-size:13px;color:#888;display:flex;gap:8px;align-items:center}'
        '.d{color:#555;font-size:14px;margin-bottom:8px}'
        '.dt{display:none;margin-top:12px;border-top:1px solid #eee;padding-top:12px}'
        '.dt.o{display:block}'
        '.s{margin-bottom:12px;font-size:14px}'
        '.s pre{background:#f8f8f4;padding:12px;border-radius:6px;font-size:13px;'
        'overflow-x:auto;max-height:400px;white-space:pre-wrap;word-break:break-word}'
    )
    intro = (
        '<div class="intro-block">'
        '<p>🏘️ 这个20居民小镇在做一件事：不先定完整需求，不假装任务从天上掉下来，让项目从日常对话、观察、协作和验证里自然长出来。</p>'
        '<p>展厅里的每一张卡片都带完整溯源：发起人是谁、谁参与了、为什么做这件事、关键对话在哪里、验证点过了没有。你点进去看到的不是静态 README，是这个项目从想法到完工的可复查证据链。</p>'
        '</div>'
    )
    hc = (
        '<!DOCTYPE html><html lang="zh-CN"><head>'
        '<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>小镇项目溯源展厅</title><style>' + css + '</style></head><body>'
        '<h1>🏘️ 小镇项目溯源展厅</h1>'
        '<div class="sub">点击项目卡片展开完整溯源 · 共' + str(len(projects)) + '个项目</div>'
        + intro
        + ''.join(cards)
        + '<script>function toggle(e){e.currentTarget.querySelector(".dt").classList.toggle("o")}</script>'
        '</body></html>'
    )
    with open(OHTML, "w", encoding="utf-8") as f:
        f.write(hc)
    print(f"OK: {len(projects)} projects -> {OHTML}")

if __name__ == "__main__":
    main()
