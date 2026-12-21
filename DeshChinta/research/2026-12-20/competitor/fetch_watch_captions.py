import html
import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

VIDEO_ID = "Us5dxhXc6j8"
URL = f"https://www.youtube.com/watch?v={VIDEO_ID}"
OUT = Path("/opt/data/obsidian-vault/DeshChinta/research/2026-12-20/competitor")
result: dict[str, Any] = {"video_id": VIDEO_ID, "url": URL, "checked_at": datetime.now(timezone.utc).isoformat(), "route": "direct watch HTML caption metadata"}
try:
    req = urllib.request.Request(URL, headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=25) as r:
        raw = r.read()
        result.update({"watch_status": r.status, "watch_bytes": len(raw), "final_url": r.geturl()})
    (OUT / f"{VIDEO_ID}-watch.html").write_bytes(raw)
    text = raw.decode("utf-8", errors="replace")
    markers = ["var ytInitialPlayerResponse = ", 'ytInitialPlayerResponse = ']
    data = None
    for marker in markers:
        p = text.find(marker)
        if p >= 0:
            try:
                data, consumed = json.JSONDecoder().raw_decode(text[p+len(marker):])
                result["player_response_chars"] = consumed
                break
            except Exception:
                pass
    if data is None:
        m = re.search(r'ytInitialPlayerResponse\s*=\s*({.+?});', text)
        if m:
            data = json.loads(m.group(1))
    if data is None:
        raise RuntimeError("ytInitialPlayerResponse not decoded")
    details = data.get("videoDetails", {})
    result["video_title"] = details.get("title")
    result["channel_name"] = details.get("author")
    result["length_seconds"] = details.get("lengthSeconds")
    micro = data.get("microformat", {}).get("playerMicroformatRenderer", {})
    result["publish_date"] = micro.get("publishDate")
    result["upload_date"] = micro.get("uploadDate")
    result["date_text"] = micro.get("dateText")
    tracks = data.get("captions", {}).get("playerCaptionsTracklistRenderer", {}).get("captionTracks", [])
    result["caption_tracks"] = [{k:t.get(k) for k in ("name","languageCode","kind","isTranslatable","vssId")} for t in tracks]
    result["caption_track_count"] = len(tracks)
    if not tracks:
        raise RuntimeError("no public caption tracks in watch-page metadata")
    track = tracks[0]
    cap_url = html.unescape(track["baseUrl"])
    result["selected_language"] = track.get("languageCode")
    req2 = urllib.request.Request(cap_url, headers={"User-Agent":"Mozilla/5.0","Referer":URL})
    with urllib.request.urlopen(req2, timeout=25) as r:
        cap = r.read()
        result.update({"caption_status": r.status, "caption_bytes": len(cap), "caption_final_url": r.geturl()})
    (OUT / f"{VIDEO_ID}-captions.xml").write_bytes(cap)
    cap_text = cap.decode("utf-8", errors="replace")
    segments = []
    for start, dur, body in re.findall(r'<text[^>]*start="([^"]+)"[^>]*dur="([^"]+)"[^>]*>(.*?)</text>', cap_text, flags=re.S):
        clean = html.unescape(re.sub(r'<[^>]+>', '', body)).replace('\n',' ').strip()
        if clean:
            segments.append({"start": float(start), "duration": float(dur), "text": clean})
    result["segment_count"] = len(segments)
    result["transcript_characters"] = sum(len(x["text"]) for x in segments)
    lines=[]
    for x in segments:
        sec=int(x['start']); lines.append(f"[{sec//60:02d}:{sec%60:02d}] {x['text']}")
    (OUT / f"{VIDEO_ID}-transcript.txt").write_text("\n".join(lines), encoding="utf-8")
    result["ok"] = bool(segments)
except Exception as exc:
    result.update({"ok":False,"error":f"{type(exc).__name__}: {exc}"})
(OUT / f"{VIDEO_ID}-caption-retrieval.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
print(json.dumps(result,ensure_ascii=False,indent=2))
