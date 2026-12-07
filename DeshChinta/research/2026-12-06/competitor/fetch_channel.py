import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

URL = "https://www.youtube.com/@EnayetChowdhuryOfficial/videos"
OUT = Path("/opt/data/obsidian-vault/DeshChinta/research/2026-12-06/competitor")
OUT.mkdir(parents=True, exist_ok=True)
req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
result = {"ok": False, "url": URL, "fetched_at": datetime.now(timezone.utc).isoformat()}
try:
    with urllib.request.urlopen(req, timeout=25) as response:
        body = response.read()
        result.update({"http_status": response.status, "bytes": len(body), "final_url": response.geturl()})
    (OUT / "channel-html-capture.html").write_bytes(body)
    text = body.decode("utf-8", errors="replace")
    title_match = re.search(r'<meta[^>]+property="og:title"[^>]+content="([^"]+)"', text)
    result["channel_og_title"] = title_match.group(1) if title_match else None

    marker = "var ytInitialData = "
    position = text.find(marker)
    if position < 0:
        marker = 'window["ytInitialData"] = '
        position = text.find(marker)
    if position < 0:
        raise RuntimeError("ytInitialData marker not found")
    start = position + len(marker)
    data, consumed = json.JSONDecoder().raw_decode(text[start:])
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

    def add_video(video_id, title, metadata, renderer):
        if not video_id or not title or video_id in seen:
            return
        seen.add(video_id)
        videos.append({"video_id": video_id, "title": title, "metadata_texts": [x for x in metadata if x], "renderer": renderer})

    def walk(node):
        if isinstance(node, dict):
            old = node.get("videoRenderer")
            if isinstance(old, dict):
                renderer_counts["videoRenderer"] += 1
                add_video(old.get("videoId"), runs_text(old.get("title", {})), [runs_text(old.get("viewCountText", {})), runs_text(old.get("publishedTimeText", {}))], "videoRenderer")
            lockup = node.get("lockupViewModel")
            if isinstance(lockup, dict):
                renderer_counts["lockupViewModel"] += 1
                meta = lockup.get("metadata", {}).get("lockupMetadataViewModel", {})
                title_value = meta.get("title", {}).get("content")
                title = title_value if isinstance(title_value, str) else runs_text(title_value or {})
                metadata = []
                rows = meta.get("metadata", {}).get("contentMetadataViewModel", {}).get("metadataRows", [])
                for row in rows if isinstance(rows, list) else []:
                    for part in row.get("metadataParts", []) if isinstance(row, dict) else []:
                        value = runs_text(part.get("text", {})) if isinstance(part, dict) else None
                        if value:
                            metadata.append(value)
                add_video(lockup.get("contentId"), title, metadata, "lockupViewModel")
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(data)
    result.update({"ok": True, "renderer_counts": renderer_counts, "unique_count": len(videos), "videos": videos, "coverage": "initial videos tab only; continuation pagination not requested"})
except Exception as exc:
    result.update({"error": f"{type(exc).__name__}: {exc}"})

(OUT / "channel-metadata.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(result, ensure_ascii=False, indent=2))
