#!/usr/bin/env python3
"""Build a single self-contained HTML page to audition UI sounds before approval.

Usage:  python3 make_audition.py SOUND_DIR OUT.html [sound_map.json]
sound_map.json (optional) maps file stem -> {"event": "...", "why": "...", "tier": "..."}
so each row shows what the sound is for. Pairs (join/leave, mute/unmute) are easier
to judge back to back, and the "Play 10x" button runs the repetition test.
"""
import base64, html, json, os, sys

sound_dir, out = sys.argv[1], sys.argv[2]
meta = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
mime = {".wav": "audio/wav", ".mp3": "audio/mpeg", ".ogg": "audio/ogg", ".m4a": "audio/mp4", ".caf": "audio/x-caf"}

rows = []
for f in sorted(os.listdir(sound_dir)):
    stem, ext = os.path.splitext(f)
    if ext.lower() not in mime:
        continue
    data = base64.b64encode(open(os.path.join(sound_dir, f), "rb").read()).decode()
    m = meta.get(stem, {})
    rows.append(f"""<div class="row"><div><b>{html.escape(m.get('event', stem))}</b>
<span class="tier">{html.escape(m.get('tier', ''))}</span><p>{html.escape(m.get('why', ''))}</p></div>
<audio id="a_{stem}" src="data:{mime[ext.lower()]};base64,{data}" preload="auto"></audio>
<button onclick="play('{stem}',1)">Play</button><button onclick="play('{stem}',10)">Play 10x</button></div>""")

page = f"""<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sound Audition</title><style>
:root{{--bg:#fafaf9;--fg:#1c1917;--mut:#78716c;--line:#e7e5e4;--acc:#1c1917}}
@media (prefers-color-scheme:dark){{:root{{--bg:#1c1917;--fg:#fafaf9;--mut:#a8a29e;--line:#44403c;--acc:#fafaf9}}}}
body{{background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,sans-serif;max-width:760px;margin:0 auto;padding:24px 16px}}
.row{{display:grid;grid-template-columns:1fr auto auto;gap:8px;align-items:center;padding:12px 0;border-bottom:1px solid var(--line)}}
p{{margin:2px 0 0;color:var(--mut);font-size:13px}} .tier{{color:var(--mut);font-size:12px;margin-left:6px}}
button{{border:1px solid var(--line);background:transparent;color:var(--fg);border-radius:8px;padding:6px 12px;cursor:pointer}}
</style></head><body><h1>Sound audition</h1>
<p>Listen on a phone speaker as well as headphones. Use Play 10x to check that frequent sounds don't get annoying.</p>
{''.join(rows)}
<script>function play(id,n){{const a=document.getElementById('a_'+id);let i=0;
const go=()=>{{a.currentTime=0;a.play();if(++i<n)setTimeout(go,900)}};go()}}</script></body></html>"""
open(out, "w").write(page)
print(f"wrote {out} with {len(rows)} sounds")
