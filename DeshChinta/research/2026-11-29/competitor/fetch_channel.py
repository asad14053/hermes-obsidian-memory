import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

URL = "https://www.youtube.com/@EnayetChowdhuryOfficial/videos"
OUT = Path("/opt/data/obsidian-vault/DeshChinta/research/2026-11-29/competitor")
OUT.mkdir(parents=True, exist_ok=True)
req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
result = {"ok": False, "url": URL, "fetched_at": datetime.now(timezone.utc).isoformat()}
try:
    with urllib.request.urlopen(req, timeout=25) as r:
        body = r.read()
        result.update({"http_status": r.status, "bytes": len(body), "final_url": r.geturl()})
    (OUT / "channel-html-capture.html").write_bytes(body)
    text = body.decode("utf-8", errors="replace")
    m = re.search(r'<meta[^>]+property="og:title"[^>]+content="([^"]+)"', text)
    result["channel_og_title"] = m.group(1) if m else None

    marker = "var ytInitialData = "
    pos = text.find(marker)
    if pos < 0:
        marker = 'window["ytInitialData"] = '
        pos = text.find(marker)
    if pos < 0:
        raise RuntimeError("ytInitialData marker not found")
    start = pos + len(marker)
    decoder = json.JSONDecoder()
    data, consumed = decoder.raw_decode(text[start:])
    result["ytInitialData_found"] = True
    result["ytInitialData_characters"] = consumed

    videos = []
    seen = set()
    renderer_counts = {"videoRenderer": 0, "lockupViewModel": 0}

    def runs_text(obj):
        if not isinstance(obj, dict):
            return None
        if isinstance(obj.get("content"), str):
            return obj["content"]
        if isinstance(obj.get("simpleText"), str):
            return obj["simpleText"]
        runs = obj.get("runs")
        if isinstance(runs, list):
            return "".join(x.get("text", "") for x in runs if isinstance(x, dict)) or None
        return None

    def add_video(vid, title, metadata, renderer):
        if not vid or not title or vid in seen:
            return
        seen.add(vid)
        videos.append({"video_id": vid, "title": title, "metadata_texts": [x for x in metadata if x], "renderer": renderer})

    def walk(x):
        if isinstance(x, dict):
            vr = x.get("videoRenderer")
            if isinstance(vr, dict):
                renderer_counts["videoRenderer"] += 1
                vid = vr.get("videoId")
                title = runs_text(vr.get("title", {}))
                metadata = [runs_text(vr.get("viewCountText", {})), runs_text(vr.get("publishedTimeText", {}))]
                add_video(vid, title, metadata, "videoRenderer")
            lm = x.get("lockupViewModel")
            if isinstance(lm, dict):
                renderer_counts["lockupViewModel"] += 1
                vid = lm.get("contentId")
                meta = lm.get("metadata", {}).get("lockupMetadataViewModel", {})
                title_value = meta.get("title", {}).get("content")
                title = title_value if isinstance(title_value, str) else runs_text(title_value or {})
                metadata = []
                rows = meta.get("metadata", {}).get("contentMetadataViewModel", {}).get("metadataRows", [])
                for row in rows if isinstance(rows, list) else []:
                    for part in row.get("metadataParts", []) if isinstance(row, dict) else []:
                        t = runs_text(part.get("text", {})) if isinstance(part, dict) else None
                        if t:
                            metadata.append(t)
                add_video(vid, title, metadata, "lockupViewModel")
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)

    walk(data)
    result.update({"ok": True, "renderer_counts": renderer_counts, "unique_count": len(videos), "videos": videos,
                   "coverage": "initial videos tab only; continuation pagination not requested"})
except Exception as e:
    result.update({"error": f"{type(e).__name__}: {e}"})

(OUT / "channel-metadata.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(result, ensure_ascii=False, indent=2))
