"""Story-reel engine: builds a HyperFrames index.html from an episode spec.
Usage (from a project folder): python ../_engine/engine.py spec.py
"""
import json, sys, runpy, html
sys.stdout.reconfigure(encoding="utf-8")
spec = runpy.run_path(sys.argv[1])
W = json.load(open("assets/words.json", encoding="utf-8"))
D = spec["DURATION"]
def T(i):  # word index -> seconds (floats pass through)
    k = int(i); return round(W[k]["start"] + (i - k), 3)

# ---------------------------------------------------------------- symbols
SKIN = "#e8c39a"
SYM = {
"man": '<circle cx="100" cy="42" r="24" fill="'+SKIN+'"/><circle cx="92" cy="40" r="2.6" fill="#2a2a2a"/><circle cx="108" cy="40" r="2.6" fill="#2a2a2a"/><path d="M92 52 Q100 57 108 52" stroke="#2a2a2a" stroke-width="2.5" fill="none" stroke-linecap="round"/><path d="M40 196 L40 112 Q40 72 100 72 Q160 72 160 112 L160 196 Z" fill="currentColor"/><path d="M92 74 L108 74 L104 120 L100 128 L96 120 Z" fill="#efe6d2"/><path d="M97 78 L103 78 L102 116 L100 120 L98 116 Z" fill="#7a2f2a"/>',
"kid": '<circle cx="100" cy="70" r="30" fill="'+SKIN+'"/><path d="M70 64 Q72 36 100 38 Q128 36 130 64 Q118 50 100 52 Q84 50 70 64Z" fill="#3a2a1e"/><circle cx="90" cy="72" r="3.4" fill="#2a2a2a"/><circle cx="110" cy="72" r="3.4" fill="#2a2a2a"/><path d="M90 85 Q100 92 110 85" stroke="#2a2a2a" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M58 196 L58 140 Q58 106 100 106 Q142 106 142 140 L142 196 Z" fill="currentColor"/>',
"woman": '<path d="M70 60 Q70 14 100 14 Q130 14 130 60 L134 92 L66 92Z" fill="#4a3426"/><circle cx="100" cy="46" r="24" fill="'+SKIN+'"/><circle cx="92" cy="44" r="2.6" fill="#2a2a2a"/><circle cx="108" cy="44" r="2.6" fill="#2a2a2a"/><path d="M93 56 Q100 60 107 56" stroke="#2a2a2a" stroke-width="2.5" fill="none" stroke-linecap="round"/><path d="M48 196 L58 112 Q62 76 100 76 Q138 76 142 112 L152 196 Z" fill="currentColor"/>',
"cap": '<path d="M100 50 L190 90 L100 130 L10 90Z" fill="#1d1d1d"/><path d="M50 108 L50 150 Q100 175 150 150 L150 108 L100 130Z" fill="#2b2b2b"/><path d="M100 90 L170 104 L170 150" stroke="#c9a45c" stroke-width="5" fill="none"/><circle cx="170" cy="156" r="9" fill="#c9a45c"/>',
"diploma": '<rect x="20" y="60" width="160" height="90" rx="10" fill="#f3ead6"/><circle cx="20" cy="105" r="22" fill="#e2d6bb"/><circle cx="180" cy="105" r="22" fill="#e2d6bb"/><rect x="88" y="56" width="24" height="98" fill="#b8473c"/><path d="M92 150 L88 186 L100 176 L112 186 L108 150Z" fill="#b8473c"/>',
"book": '<path d="M20 50 Q60 38 100 56 L100 170 Q60 152 20 164Z" fill="#e9dcc0"/><path d="M180 50 Q140 38 100 56 L100 170 Q140 152 180 164Z" fill="#f6eedc"/><path d="M100 56 L100 170" stroke="#b49b6a" stroke-width="3"/>',
"cash": '<g transform="rotate(-8 100 100)"><rect x="18" y="58" width="164" height="88" rx="8" fill="#4f8a5b"/><rect x="28" y="68" width="144" height="68" rx="5" fill="none" stroke="#a9d3a1" stroke-width="3"/><circle cx="100" cy="102" r="24" fill="#a9d3a1"/><text x="100" y="114" text-anchor="middle" font-size="34" font-weight="700" fill="#2f5e39" font-family="Times New Roman">$</text></g>',
"coin": '<circle cx="100" cy="100" r="80" fill="#c9a45c"/><circle cx="100" cy="100" r="62" fill="none" stroke="#f1d99a" stroke-width="6"/><text x="100" y="128" text-anchor="middle" font-size="84" font-weight="700" fill="#7d5d21" font-family="Times New Roman">$</text>',
"debt": '<rect x="44" y="20" width="112" height="160" rx="8" fill="#f3ead6"/><rect x="62" y="44" width="76" height="8" fill="#cbbd9e"/><rect x="62" y="64" width="60" height="8" fill="#cbbd9e"/><rect x="62" y="84" width="70" height="8" fill="#cbbd9e"/><text x="100" y="156" text-anchor="middle" font-size="52" font-weight="700" fill="#c0392b" font-family="Times New Roman">-$$$</text>',
"store": '<rect x="30" y="80" width="140" height="110" fill="#e9dcc0"/><path d="M20 80 L40 40 L160 40 L180 80Z" fill="#b8473c"/><path d="M40 40 L52 80 M64 40 L76 80 M88 40 L100 80 M112 40 L124 80 M136 40 L148 80" stroke="#f3ead6" stroke-width="10"/><rect x="84" y="120" width="34" height="70" fill="#6b4a32"/><rect x="42" y="104" width="32" height="30" fill="#8fb5c7"/><rect x="128" y="104" width="32" height="30" fill="#8fb5c7"/>',
"tower": '<rect x="50" y="20" width="100" height="176" fill="#5d6f68"/><rect x="38" y="190" width="124" height="8" fill="#3e4c47"/>' + "".join(f'<rect x="{62+c*28}" y="{34+r*26}" width="18" height="16" fill="#e9d29a"/>' for r in range(6) for c in range(3)),
"icecream": '<path d="M70 104 L100 194 L130 104Z" fill="#d8a35d"/><path d="M76 112 L124 112 M82 130 L118 130 M88 148 L112 148" stroke="#b07d3a" stroke-width="3"/><circle cx="100" cy="78" r="34" fill="#f2b5c4"/><circle cx="78" cy="98" r="22" fill="#f6c7d3"/><circle cx="122" cy="98" r="22" fill="#f6c7d3"/><circle cx="104" cy="50" r="8" fill="#c0392b"/>',
"trap": '<rect x="16" y="130" width="168" height="40" rx="6" fill="#b7864f"/><rect x="16" y="160" width="168" height="10" fill="#8c623a"/><path d="M40 130 L40 70 L160 70 L160 130" stroke="#b9c0c4" stroke-width="8" fill="none"/><circle cx="100" cy="116" r="16" fill="#c9a45c"/><text x="100" y="124" text-anchor="middle" font-size="22" font-weight="700" fill="#7d5d21" font-family="Times New Roman">$</text>',
"clock": '<circle cx="100" cy="100" r="78" fill="#f3ead6" stroke="#c9a45c" stroke-width="10"/><path d="M100 100 L100 50 M100 100 L136 118" stroke="#2a2a2a" stroke-width="8" stroke-linecap="round"/><circle cx="100" cy="100" r="7" fill="#2a2a2a"/>',
"bulb": '<g opacity=".9" stroke="#f1d99a" stroke-width="7" stroke-linecap="round"><path d="M100 6 L100 24 M30 34 L44 48 M170 34 L156 48 M8 100 L26 100 M174 100 L192 100"/></g><path d="M100 36 Q150 36 150 92 Q150 120 126 140 L126 160 L74 160 L74 140 Q50 120 50 92 Q50 36 100 36Z" fill="#f1cf6b"/><rect x="74" y="164" width="52" height="12" rx="4" fill="#9aa3a6"/><rect x="80" y="180" width="40" height="10" rx="4" fill="#7d8588"/><path d="M86 136 L86 104 L100 118 L114 104 L114 136" stroke="#b5871f" stroke-width="5" fill="none"/>',
"lock": '<path d="M62 92 L62 66 Q62 28 100 28 Q138 28 138 66 L138 92" stroke="#9aa3a6" stroke-width="16" fill="none"/><rect x="42" y="88" width="116" height="96" rx="12" fill="#7d8588"/><circle cx="100" cy="128" r="12" fill="#2a2a2a"/><rect x="95" y="132" width="10" height="26" fill="#2a2a2a"/>',
"key": '<circle cx="58" cy="100" r="36" fill="none" stroke="#c9a45c" stroke-width="16"/><path d="M92 100 L180 100 M150 100 L150 128 M172 100 L172 122" stroke="#c9a45c" stroke-width="16" stroke-linecap="round"/>',
"brief": '<rect x="24" y="66" width="152" height="110" rx="12" fill="#6b4a32"/><path d="M74 66 L74 46 Q74 38 82 38 L118 38 Q126 38 126 46 L126 66" stroke="#4e3524" stroke-width="10" fill="none"/><rect x="24" y="106" width="152" height="10" fill="#4e3524"/><rect x="88" y="100" width="24" height="22" rx="3" fill="#c9a45c"/>',
"crown": '<path d="M24 150 L34 60 L74 104 L100 44 L126 104 L166 60 L176 150Z" fill="#c9a45c"/><rect x="24" y="150" width="152" height="22" rx="4" fill="#b08a3e"/><circle cx="100" cy="44" r="10" fill="#f1d99a"/>',
"x": '<path d="M40 40 L160 160 M160 40 L40 160" stroke="#c0392b" stroke-width="26" stroke-linecap="round"/>',
"check": '<path d="M36 104 L84 150 L166 52" stroke="#6fbf7f" stroke-width="26" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
"arrowL": '<path d="M180 100 L40 100 M80 56 L36 100 L80 144" stroke="#c9a45c" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
"arrowR": '<path d="M20 100 L160 100 M120 56 L164 100 L120 144" stroke="#c9a45c" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
"garage": '<path d="M14 90 L100 30 L186 90 L186 192 L14 192Z" fill="#d9c9a6"/><path d="M8 94 L100 26 L192 94" stroke="#8c3b33" stroke-width="14" fill="none" stroke-linejoin="round"/><rect x="44" y="104" width="112" height="88" fill="#6b5a4a"/>' + "".join(f'<rect x="44" y="{110+k*18}" width="112" height="4" fill="#57483b"/>' for k in range(5)),
"house": '<path d="M30 96 L100 40 L170 96 L170 190 L30 190Z" fill="#e9dcc0"/><path d="M20 100 L100 34 L180 100" stroke="#5d6f68" stroke-width="14" fill="none" stroke-linejoin="round"/><rect x="84" y="130" width="34" height="60" fill="#6b4a32"/><circle cx="111" cy="160" r="3" fill="#c9a45c"/><rect x="44" y="114" width="28" height="26" fill="#8fb5c7"/><rect x="132" y="114" width="28" height="26" fill="#8fb5c7"/>',
"tube": '<g transform="rotate(-25 100 100)"><path d="M60 40 L140 40 L130 160 L70 160Z" fill="#f3ead6"/><rect x="60" y="40" width="80" height="14" fill="#cbbd9e"/><rect x="84" y="160" width="32" height="26" rx="4" fill="#4f7fa8"/><path d="M68 90 L132 90 L128 120 L72 120Z" fill="#b8473c"/></g>',
"milk": '<path d="M60 70 L100 40 L140 70 L140 186 L60 186Z" fill="#f6f1e6"/><path d="M60 70 L100 40 L140 70Z" fill="#d6e2ea"/><rect x="60" y="100" width="80" height="50" fill="#4f7fa8"/><text x="100" y="136" text-anchor="middle" font-size="26" font-weight="700" fill="#f6f1e6" font-family="Times New Roman">MILK</text>',
"mold": '<rect x="20" y="90" width="160" height="80" rx="10" fill="#7d8588"/><rect x="20" y="90" width="160" height="16" fill="#9aa3a6"/><circle cx="60" cy="132" r="22" fill="#5c6366"/><circle cx="140" cy="132" r="22" fill="#5c6366"/><circle cx="60" cy="132" r="15" fill="#c9a45c"/><circle cx="140" cy="132" r="15" fill="#c9a45c"/><path d="M100 30 L100 90" stroke="#e07a3a" stroke-width="10"/><path d="M86 20 Q100 -6 114 20 Q118 34 100 40 Q82 34 86 20Z" fill="#f1a33a"/>',
"glow": '<circle cx="100" cy="100" r="96" fill="url(#glowg)"/>',
}

# ---------------------------------------------------------------- build
scenes = spec["SCENES"]
html_sc = []; js = []
pop_times = []; cut_times = []
for si, sc in enumerate(scenes):
    a = 0.0 if si == 0 else T(sc["start"]); b = T(scenes[si+1]["start"]) if si+1 < len(scenes) else D
    sid = f"s{si}"
    if si: cut_times.append(a)
    parts = []
    # titles: list of (text, at, style)
    for ti, tt in enumerate(sc.get("titles", [])):
        txt, at = tt[0], tt[1]; cls = tt[2] if len(tt) > 2 else "t1"
        y = tt[3] if len(tt) > 3 else (300 if cls != "hook" else 270)
        words = "".join(f'<span class="tw">{html.escape(x)}</span> ' for x in txt.split(" "))
        parts.append(f'<div id="{sid}t{ti}" class="title {cls}" style="top:{y+60}px">{words}</div>')
        t0 = T(at) - a
        if cls == "hook" and si == 0 and at == 0:
            js.append(f'tl.fromTo("#{sid}t{ti} .tw",{{scale:1}},{{scale:1.04,duration:.25,yoyo:true,repeat:1,stagger:.05,ease:"sine.inOut"}},{a+0.1});')
        else:
            js.append(f'tl.fromTo("#{sid}t{ti} .tw",{{opacity:0,y:50,scale:.7}},{{opacity:1,y:0,scale:1,duration:.5,stagger:.07,ease:"back.out(2)"}},{a+max(t0,0.05):.3f});')
        if len(tt) > 4:  # hide time
            js.append(f'tl.to("#{sid}t{ti}",{{opacity:0,y:-30,duration:.3,ease:"power2.in"}},{T(tt[4])-0.3:.3f});')
    # items
    for ii, it in enumerate(sc.get("items", [])):
        kind, x, y, s = it[0], it[1], it[2], it[3]; anim = it[4]; at = it[5]; o = it[6] if len(it) > 6 else {}
        iid = f"{sid}i{ii}"; color = o.get("color", "#8a9a91")
        if kind == "text":
            inner = f'<div class="lbl" style="font-size:{o.get("fs",48)}px;color:{color}">{html.escape(o["txt"])}</div>'
            st = f'left:{x-300}px;top:{y-s//2}px;width:600px;height:{s}px'
        else:
            flip = ' transform="translate(200 0) scale(-1 1)"' if o.get("flip") else ""
            inner = f'<svg viewBox="0 0 200 200" width="{s}" height="{s}" style="color:{color};overflow:visible"><g{flip}>{SYM[kind]}</g></svg>'
            st = f'left:{x-s//2}px;top:{y-s//2}px;width:{s}px;height:{s}px'
        lab = ""
        if o.get("label"):
            lab = f'<div class="ilab" style="color:{o.get("lc","#efe6d2")}">{html.escape(o["label"])}</div>'
        parts.append(f'<div id="{iid}" class="it" style="{st}"><div class="in">{inner}{lab}</div></div>')
        t = a + max(T(at) - a, 0) if at is not None else a
        sel = f"#{iid} .in"
        if at == 0 and si == 0: pass  # frame-0 element: already visible
        elif anim == "pop":  js.append(f'tl.fromTo("{sel}",{{scale:0,rotation:-12}},{{scale:1,rotation:0,duration:.6,ease:"back.out(2.2)"}},{t:.3f});'); pop_times.append(t)
        elif anim == "drop": js.append(f'tl.fromTo("{sel}",{{y:-1500}},{{y:0,duration:.8,ease:"bounce.out"}},{t:.3f});'); pop_times.append(t+.45)
        elif anim == "left": js.append(f'tl.fromTo("{sel}",{{x:-1300}},{{x:0,duration:.8,ease:"power3.out"}},{t:.3f});')
        elif anim == "right":js.append(f'tl.fromTo("{sel}",{{x:1300}},{{x:0,duration:.8,ease:"power3.out"}},{t:.3f});')
        elif anim == "rise": js.append(f'tl.fromTo("{sel}",{{y:260,opacity:0}},{{y:0,opacity:1,duration:.7,ease:"power3.out"}},{t:.3f});')
        elif anim == "fade": js.append(f'tl.fromTo("{sel}",{{opacity:0}},{{opacity:1,duration:.6}},{t:.3f});')
        elif anim == "stamp":js.append(f'tl.fromTo("{sel}",{{scale:2.6,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"power4.in"}},{t:.3f});'); pop_times.append(t+.33)
        if o.get("bob"):
            n = max(1, int((b - t - 1) / 1.6))
            js.append(f'tl.to("#{iid}",{{y:-14,duration:.8,yoyo:true,repeat:{n*2-1},ease:"sine.inOut"}},{t+.7:.3f});')
        for k, v in o.items():
            if k == "dim": js.append(f'tl.to("#{iid}",{{opacity:.3,duration:.5}},{T(v):.3f});')
            if k == "shake": js.append(f'tl.fromTo("#{iid}",{{x:0}},{{x:16,duration:.06,yoyo:true,repeat:7,ease:"none"}},{T(v):.3f});')
            if k == "sad": js.append(f'tl.to("#{iid}",{{rotation:-8,y:30,duration:.8,ease:"power2.out"}},{T(v):.3f});')
            if k == "melt": js.append(f'tl.to("#{iid}",{{scaleY:.45,scaleX:1.25,y:70,duration:1.6,ease:"power1.in",transformOrigin:"50% 100%"}},{T(v):.3f});')
            if k == "grow": js.append(f'tl.to("#{iid}",{{scale:{o.get("gs",1.25)},duration:.8,ease:"back.out(1.6)"}},{T(v):.3f});'); pop_times.append(T(v))
            if k == "move": js.append(f'tl.to("#{iid}",{{x:{v[1]},y:{v[2]},duration:{v[3] if len(v)>3 else 1.2},ease:"power2.inOut"}},{T(v[0]):.3f});')
            if k == "fly": js.append(f'tl.to("#{iid}",{{x:{v[1]},y:{v[2]},rotation:25,scale:.5,opacity:0,duration:.9,ease:"power2.in"}},{T(v[0]):.3f});')
            if k == "hide": js.append(f'tl.to("#{iid}",{{opacity:0,scale:.8,duration:.35}},{T(v):.3f});')
    # coin rain
    for ri, rr in enumerate(sc.get("rain", [])):
        kind, at, n = rr[0], rr[1], rr[2]
        for k in range(n):
            x = 160 + (k * 137) % 760; s = 70 + (k * 29) % 50; dly = (k * 0.11) % 0.9
            rid = f"{sid}r{ri}_{k}"
            parts.append(f'<div id="{rid}" class="it" style="left:{x}px;top:-200px;width:{s}px;height:{s}px"><svg viewBox="0 0 200 200" width="{s}" height="{s}">{SYM[kind]}</svg></div>')
            js.append(f'tl.fromTo("#{rid}",{{y:0,rotation:{(k*47)%90-45}}},{{y:{1500+(k*53)%300},rotation:{(k*83)%360},duration:{1.6+(k%3)*.3},ease:"power1.in"}},{T(at)+dly:.3f});')
        pop_times.append(T(at))
    html_sc.append(f'<div id="{sid}" class="clip scene" data-start="{a:.3f}" data-duration="{b-a:.3f}" data-track-index="1" data-track-kind="graphics"><div class="cam" id="{sid}cam">{"".join(parts)}</div></div>')
    # camera: slow push-in + scene transitions
    js.append(f'tl.fromTo("#{sid}cam",{{scale:1}},{{scale:1.06,duration:{b-a:.3f},ease:"none"}},{a:.3f});')
    if si:
        js.append(f'tl.fromTo("#{sid}cam",{{opacity:0,x:-120,filter:"blur(8px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:.45,ease:"power3.out"}},{a:.3f});')
    if si + 1 < len(scenes):
        js.append(f'tl.to("#{sid}cam",{{opacity:0,x:120,filter:"blur(8px)",duration:.3,ease:"power2.in"}},{b-0.3:.3f});')

# captions
G = spec["CAPS"]; caps = ""
for gi, (a, b) in enumerate(G):
    st = W[a]["start"]; en = W[b+1]["start"] if b+1 < len(W) else D - 0.1
    spans = "".join(f'<span class="w" id="w{i}">{html.escape(W[i]["text"])}</span> ' for i in range(a, b+1))
    caps += f'<div id="cap{gi}" class="clip cap" data-start="{st:.3f}" data-duration="{en-st:.3f}" data-track-index="2"><div class="capin">{spans}</div></div>\n'
gold = spec.get("GOLD_WORDS", [])
js.append("const WT=" + json.dumps([round(w["start"], 3) for w in W]) + ";")
js.append('WT.forEach((s,i)=>{const e=document.getElementById("w"+i); if(e) tl.fromTo(e,{color:"rgba(239,230,210,.45)",scale:1},{color:"'+'#efe6d2'+'",scale:1.08,duration:.12},s).to(e,{scale:1,duration:.15},s+.12);});')
js.append("[" + ",".join(map(str, gold)) + '].forEach(i=>tl.to("#w"+i,{color:"#e3bd6a",duration:.1},WT[i]+.02));')
js.append('document.querySelectorAll(".cap").forEach(c=>tl.fromTo(c.firstElementChild,{opacity:0,y:20},{opacity:1,y:0,duration:.18,ease:"power3.out"},+c.dataset.start));')
# particles
pts = "".join(f'<div class="pt" id="pt{k}" style="left:{(k*197)%1040+20}px;top:{(k*331)%1880}px;width:{4+k%5}px;height:{4+k%5}px;opacity:{.15+(k%4)*.08}"></div>' for k in range(26))
js.append(f'for(let k=0;k<26;k++) tl.to("#pt"+k,{{y:-(200+(k*37)%300),duration:{D},ease:"none"}},0);')

# audio
aud = [f'<audio id="voice" class="clip" src="assets/voice.wav" data-start="0" data-duration="{D}" data-track-index="3" data-volume="1"></audio>',
       f'<audio id="bed" class="clip" src="assets/sfx/bed.wav" data-start="0" data-duration="{D}" data-track-index="4" data-volume="1"></audio>']
n = 0
for k, t in enumerate(cut_times):
    aud.append(f'<audio id="wh{k}" class="clip" src="assets/sfx/whoosh{1+k%2}.wav" data-start="{max(t-0.35,0):.3f}" data-duration="1.6" data-track-index="5" data-volume="0.8"></audio>')
last = -9
for k, t in enumerate(sorted(pop_times)):
    if t - last < 0.35: continue
    last = t
    aud.append(f'<audio id="pp{k}" class="clip" src="assets/sfx/pop{1+k%2}.wav" data-start="{t+0.03:.3f}" data-duration="0.6" data-track-index="6" data-volume="1"></audio>')
bt = T(spec["BOOM"])
aud.append(f'<audio id="boom" class="clip" src="assets/sfx/boom.wav" data-start="{bt-0.05:.3f}" data-duration="3" data-track-index="7" data-volume="1"></audio>')

tpl = open(__file__.replace("engine.py", "shell.html"), encoding="utf-8").read()
out = (tpl.replace("{{D}}", str(D)).replace("{{SCENES}}", "\n".join(html_sc)).replace("{{CAPS}}", caps)
          .replace("{{PTS}}", pts).replace("{{AUDIO}}", "\n".join(aud)).replace("{{JS}}", "\n".join(js)))
open("index.html", "w", encoding="utf-8").write(out)
print("built", len(scenes), "scenes,", len(aud), "audio clips")
