"""CTG Signal Analyzer (design v2).   Lancer :  streamlit run app_design_v2.py"""
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

import commun as C
import partie1_acquisition as P1
import partie2_frequentiel as P2
import partie3_correlations as P3
import partie4_tempsfreq_ml as P4

# =========================================================================== DESIGN
DESIGN_VERSION = "v2"
BPM_ANIMATION = 100      # rythme décoratif de l'animation (140 = rythme fœtal)
HAUTEUR_HERO = 420

CSS = """<style>
:root{ --cyan:#38bdf8; --encre:#0b2a5b; --rose:#ff3d77; }
.stApp{
  background:
    radial-gradient(900px 520px at 78% -6%, rgba(56,189,248,.34), transparent 60%),
    radial-gradient(700px 520px at 4% 32%, rgba(37,99,235,.34), transparent 62%),
    linear-gradient(rgba(96,165,250,.07) 1px, transparent 1px) 0 0/46px 46px,
    linear-gradient(90deg, rgba(96,165,250,.07) 1px, transparent 1px) 0 0/46px 46px,
    linear-gradient(180deg, #04122b 0%, #0a2a5c 55%, #06183a 100%) !important;
  background-attachment: fixed !important;
}
[data-testid="stHeader"]{ background:rgba(4,18,43,.55) !important; backdrop-filter:blur(8px); }
[data-testid="stHeader"] button, [data-testid="stHeader"] svg, [data-testid="stHeader"] span{ color:#cfe8ff !important; }
footer{ visibility:hidden; }
[data-testid="stMainBlockContainer"], .block-container{
  max-width:1280px !important;
  margin:3.2rem auto 2rem !important;
  padding:1.6rem 2rem 2rem !important;
  background:rgba(246,250,255,.97) !important;
  border:1px solid rgba(56,189,248,.55);
  border-radius:24px;
  box-shadow:0 0 0 4px rgba(56,189,248,.08), 0 0 70px rgba(37,99,235,.45), inset 0 0 40px rgba(56,189,248,.08);
  animation:ctgEntree .7s ease both;
}
@keyframes ctgEntree{ from{opacity:0; transform:translateY(10px);} to{opacity:1; transform:none;} }
@keyframes ctgBat{ 0%,100%{transform:scale(1)} 15%{transform:scale(1.28)} 30%{transform:scale(1)} 45%{transform:scale(1.16)} }
[data-testid="stSidebar"]{
  background:linear-gradient(180deg,#05173a 0%,#0b2f6b 100%) !important;
  border-right:1px solid rgba(56,189,248,.35);
}
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3,
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p{ color:#dbeafe !important; }
[data-testid="stSidebar"] h2{ padding-bottom:.4rem; border-bottom:1px solid rgba(56,189,248,.35); }
.block-container h2, .block-container h3{ color:var(--encre); }
[data-testid="stFileUploaderDropzone"]{
  border:1.5px dashed var(--cyan); border-radius:16px; background:rgba(14,165,233,.06);
  transition:background .2s, box-shadow .2s;
}
[data-testid="stFileUploaderDropzone"]:hover{ background:rgba(14,165,233,.12); box-shadow:0 0 22px rgba(56,189,248,.35); }
.stTabs [data-baseweb="tab-list"]{ gap:6px; padding:6px; background:#e6f1ff; border-radius:14px; border:1px solid #cfe3ff; }
.stTabs button[data-baseweb="tab"]{ border-radius:10px; padding:8px 16px; height:auto; font-weight:600; }
.stTabs button[data-baseweb="tab"] p{ color:#27527f; }
.stTabs button[aria-selected="true"]{ background:linear-gradient(90deg,#2563eb,#0ea5e9); box-shadow:0 0 16px rgba(14,165,233,.55); }
.stTabs button[aria-selected="true"] p{ color:#fff; }
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"]{ display:none; }
[data-testid="stMetric"]{
  background:linear-gradient(145deg,#ffffff,#eaf3ff);
  border:1px solid #bfdbfe; border-left:4px solid var(--cyan);
  border-radius:14px; padding:14px 18px; box-shadow:0 6px 22px rgba(37,99,235,.12);
}
[data-testid="stMetricValue"]{ color:var(--encre); }
[data-testid="stMetricLabel"] p{ color:#3b6a99; font-weight:600; }
[data-testid="stDataFrame"]{ border:1px solid #cfe3ff; border-radius:12px; overflow:hidden; }
[data-testid="stAlert"]{ border-radius:14px; }
.stButton > button, .stDownloadButton > button{
  border-radius:12px; border:1px solid rgba(56,189,248,.6); transition:box-shadow .2s, transform .2s;
}
.stButton > button:hover, .stDownloadButton > button:hover{ box-shadow:0 0 18px rgba(56,189,248,.5); transform:translateY(-1px); }
.etapes{ display:grid; grid-template-columns:repeat(3,1fr); gap:14px; margin:4px 0 18px; }
.etape{
  display:flex; gap:14px; align-items:flex-start; padding:16px 18px;
  background:linear-gradient(145deg,#ffffff,#eaf3ff); border:1px solid #bfdbfe; border-radius:16px;
  box-shadow:0 6px 22px rgba(37,99,235,.10);
}
.etape .num{
  flex:0 0 auto; width:34px; height:34px; border-radius:50%; display:flex; align-items:center; justify-content:center;
  font-weight:800; color:#fff; background:linear-gradient(135deg,#2563eb,#0ea5e9); box-shadow:0 0 14px rgba(14,165,233,.55);
}
.etape b{ display:block; color:#0b2a5b; font-size:15px; margin-bottom:3px; }
.etape span{ color:#3b6a99; font-size:13.5px; line-height:1.45; }
@media (max-width:760px){ .etapes{ grid-template-columns:1fr; } }
@media (max-width:640px){
  [data-testid="stMainBlockContainer"], .block-container{ padding:1rem 1rem 1.5rem !important; border-radius:18px; }
}
@media (prefers-reduced-motion: reduce){ [data-testid="stMainBlockContainer"], .block-container{ animation:none; } }
</style>"""

ETAPES_HTML = (
    '<div class="etapes">'
    '<div class="etape"><div class="num">1</div><div><b>Déposez l\'enregistrement</b>'
    '<span>CSV, TXT, Excel ou PhysioNet (.hea + .dat ensemble).</span></div></div>'
    '<div class="etape"><div class="num">2</div><div><b>Vérifiez les colonnes</b>'
    '<span>Choisissez le temps, le FHR et les contractions dans la barre latérale.</span></div></div>'
    '<div class="etape"><div class="num">3</div><div><b>Lisez l\'analyse</b>'
    '<span>Synthèse, fréquences, corrélations et temps-fréquence en cinq onglets.</span></div></div>'
    '</div>'
)

# Bandeau de secours (sans JavaScript) si le composant animé ne peut pas s'afficher
HERO_SECOURS = (
    '<div style="background:linear-gradient(120deg,#04122b,#0a2a5c 55%,#0b3a7e);border:1px solid rgba(56,189,248,.55);'
    'border-radius:22px;padding:28px 32px;display:flex;align-items:center;justify-content:space-between;gap:20px;'
    'margin-bottom:16px;">'
    '<div><div style="color:#7dd3fc;font-weight:700;font-size:12px;letter-spacing:.14em;">'
    'MATERNAL &amp; FETAL SIGNAL TECHNOLOGY</div>'
    '<div style="color:#fff;font-size:38px;font-weight:800;margin:8px 0;">CTG Signal Analyzer</div>'
    '<div style="color:#bcd7f5;font-size:16px;">Plateforme intelligente de visualisation et d\'analyse des signaux '
    'cardiaques fœtaux et des contractions utérines.</div></div>'
    '<div style="font-size:84px;filter:drop-shadow(0 0 18px #ff2d6f);animation:ctgBat 1s ease-in-out infinite;">❤️</div>'
    '</div>'
)

HERO_HTML = """<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
html,body{margin:0;padding:0;background:transparent;overflow:hidden;
  font-family:"Segoe UI",system-ui,-apple-system,Roboto,Helvetica,Arial,sans-serif;}
#hero{
  position:relative; width:100%; height:100vh; box-sizing:border-box;
  border-radius:22px; overflow:hidden; border:1px solid rgba(56,189,248,.55);
  background:
    radial-gradient(520px 330px at 78% 38%, rgba(37,99,235,.60), transparent 70%),
    linear-gradient(rgba(96,165,250,.10) 1px, transparent 1px) 0 0/40px 40px,
    linear-gradient(90deg, rgba(96,165,250,.10) 1px, transparent 1px) 0 0/40px 40px,
    linear-gradient(120deg,#04122b 0%,#0a2a5c 55%,#0b3a7e 100%);
  box-shadow:inset 0 0 70px rgba(56,189,248,.16);
}
.br{position:absolute; width:26px; height:26px; border:2px solid #38bdf8; opacity:.8; z-index:1;}
.br.tl{top:12px; left:12px; border-right:none; border-bottom:none;}
.br.tr{top:12px; right:12px; border-left:none; border-bottom:none;}
.br.bl{bottom:12px; left:12px; border-right:none; border-top:none;}
.br.brr{bottom:12px; right:12px; border-left:none; border-top:none;}
.bin{position:absolute; z-index:1; font:11px/1 ui-monospace,Consolas,monospace;
  color:rgba(147,197,253,.38); letter-spacing:.08em; white-space:nowrap; animation:scintille 4s ease-in-out infinite;}
@keyframes scintille{0%,100%{opacity:.35} 50%{opacity:.9}}
.ver{position:absolute; z-index:4; right:46px; bottom:16px; font:10px/1 ui-monospace,Consolas,monospace;
  color:rgba(186,230,253,.55);}
.bars{position:absolute; z-index:1; display:flex; gap:4px; align-items:flex-end; height:44px;}
.bars i{display:block; width:6px; height:var(--h); transform-origin:bottom;
  background:linear-gradient(#7dd3fc,#2563eb); border-radius:1px; animation:barre 1.8s ease-in-out infinite;}
.bars i:nth-child(2n){animation-delay:.3s} .bars i:nth-child(3n){animation-delay:.7s} .bars i:nth-child(5n){animation-delay:1.1s}
@keyframes barre{0%,100%{transform:scaleY(.45)} 50%{transform:scaleY(1)}}
#hud{position:absolute; z-index:1; transform:translate(-50%,-50%); pointer-events:none;}
#hud svg{width:100%; height:100%; overflow:visible;}
.rot{transform-origin:50% 50%; animation:tourne 40s linear infinite;}
.rot.inv{animation-direction:reverse; animation-duration:26s;}
.rot.lent{animation-duration:70s;}
@keyframes tourne{to{transform:rotate(360deg)}}
#halo{position:absolute; z-index:1; transform:translate(-50%,-50%); pointer-events:none; border-radius:50%;
  background:radial-gradient(circle, rgba(255,45,111,.60) 0%, rgba(255,45,111,.20) 40%, transparent 68%);}
canvas{position:absolute; left:0; top:0; z-index:2; pointer-events:none;}
#heart{position:absolute; z-index:3; transform:translate(-50%,-50%); will-change:transform,filter;}
#heart svg{width:100%; height:100%; display:block; overflow:visible;}
.noeud{animation:scintille 2.6s ease-in-out infinite;}
.noeud:nth-child(2n){animation-delay:.6s} .noeud:nth-child(3n){animation-delay:1.3s}
.txt{position:absolute; z-index:4; left:34px; top:32px; max-width:52%;}
.eyebrow{display:flex; align-items:center; gap:9px; font-size:12px; font-weight:700; letter-spacing:.14em; color:#7dd3fc;}
#dot{width:9px; height:9px; border-radius:50%; background:#ff3d77; box-shadow:0 0 12px #ff3d77; will-change:transform,opacity;}
h1{margin:10px 0 8px; font-size:clamp(26px,4.3vw,48px); line-height:1.05; font-weight:800;
  letter-spacing:-.02em; color:#fff; text-shadow:0 0 28px rgba(56,189,248,.55);}
p.sous{margin:0; font-size:clamp(13px,1.45vw,17px); line-height:1.5; color:#bcd7f5; max-width:520px;}
.chips{display:flex; flex-wrap:wrap; gap:8px; margin-top:14px;}
.chip{font-size:12px; font-weight:600; color:#bae6fd; padding:4px 12px; border-radius:999px;
  border:1px solid rgba(56,189,248,.5); background:rgba(14,165,233,.12);}
@media (max-width:640px){
  .txt{left:20px; top:24px; max-width:64%} p.sous{display:none} .chips{display:none} .bars,.bin{display:none}
}
@media (prefers-reduced-motion: reduce){ *{animation:none !important} }
</style></head>
<body>
<div id="hero">
  <div class="br tl"></div><div class="br tr"></div><div class="br bl"></div><div class="br brr"></div>
  <span class="bin" style="left:34px; bottom:44px;">01 10 01 1010 01 10 01</span>
  <span class="bin" style="left:46%; top:16px;">10 01 10 0110 10 01</span>
  <span class="bin" style="right:34px; bottom:44px; animation-delay:1.2s">0110 01 10 01 1001</span>
  <span class="ver">design __VERSION__</span>
  <div class="bars" style="right:34px; top:30px;">
    <i style="--h:18px"></i><i style="--h:34px"></i><i style="--h:26px"></i><i style="--h:44px"></i>
    <i style="--h:30px"></i><i style="--h:38px"></i><i style="--h:22px"></i>
  </div>

  <div id="halo"></div>
  <div id="hud">
    <svg viewBox="0 0 200 200" fill="none">
      <g class="rot"><circle cx="100" cy="100" r="96" stroke="#38bdf8" stroke-width="2" stroke-dasharray="2 7" opacity=".55"/></g>
      <g class="rot inv"><circle cx="100" cy="100" r="86" stroke="#2563eb" stroke-width="6" stroke-dasharray="64 30 22 44" opacity=".85"/></g>
      <circle cx="100" cy="100" r="76" stroke="#7dd3fc" stroke-width="1" opacity=".5"/>
      <g class="rot lent"><circle cx="100" cy="100" r="68" stroke="#7dd3fc" stroke-width="6" stroke-dasharray="1 5" opacity=".35"/></g>
    </svg>
  </div>

  <canvas id="cv"></canvas>

  <div id="heart" role="img" aria-label="Coeur qui bat">
    <svg viewBox="0 0 32 29.6">
      <defs>
        <linearGradient id="gc" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stop-color="#ff9dbd"/><stop offset=".5" stop-color="#ff2d6f"/><stop offset="1" stop-color="#a80f3a"/>
        </linearGradient>
        <clipPath id="hc"><path d="M23.6,0c-3.4,0-6.3,2.7-7.6,5.6C14.7,2.7,11.8,0,8.4,0C3.8,0,0,3.8,0,8.4c0,9.4,9.5,11.9,16,21.2c6.1-9.3,16-12.1,16-21.2C32,3.8,28.2,0,23.6,0z"/></clipPath>
      </defs>
      <path d="M23.6,0c-3.4,0-6.3,2.7-7.6,5.6C14.7,2.7,11.8,0,8.4,0C3.8,0,0,3.8,0,8.4c0,9.4,9.5,11.9,16,21.2c6.1-9.3,16-12.1,16-21.2C32,3.8,28.2,0,23.6,0z" fill="url(#gc)"/>
      <g clip-path="url(#hc)">
        <path d="M8 6L16 9L24 6M8 6L5 13M8 6L12 14M16 9L12 14M16 9L20 14M24 6L20 14M24 6L27 13M5 13L12 14L20 14L27 13M5 13L10 20M12 14L10 20M12 14L16 18M20 14L16 18M20 14L22 20M27 13L22 20M10 20L16 18L22 20M10 20L16 26M16 18L16 26M22 20L16 26M16 9L16 18"
              stroke="#fff" stroke-opacity=".38" stroke-width=".28" fill="none"/>
        <g fill="#fff">
          <circle class="noeud" cx="8" cy="6" r=".55"/><circle class="noeud" cx="16" cy="9" r=".6"/>
          <circle class="noeud" cx="24" cy="6" r=".55"/><circle class="noeud" cx="5" cy="13" r=".5"/>
          <circle class="noeud" cx="12" cy="14" r=".6"/><circle class="noeud" cx="20" cy="14" r=".6"/>
          <circle class="noeud" cx="27" cy="13" r=".5"/><circle class="noeud" cx="10" cy="20" r=".5"/>
          <circle class="noeud" cx="16" cy="18" r=".6"/><circle class="noeud" cx="22" cy="20" r=".5"/>
          <circle class="noeud" cx="16" cy="26" r=".5"/>
        </g>
        <ellipse cx="9.5" cy="6" rx="4.2" ry="2.2" transform="rotate(-28 9.5 6)" fill="#fff" fill-opacity=".28"/>
      </g>
      <path d="M23.6,0c-3.4,0-6.3,2.7-7.6,5.6C14.7,2.7,11.8,0,8.4,0C3.8,0,0,3.8,0,8.4c0,9.4,9.5,11.9,16,21.2c6.1-9.3,16-12.1,16-21.2C32,3.8,28.2,0,23.6,0z"
            fill="none" stroke="#ffd3e2" stroke-opacity=".85" stroke-width=".35"/>
    </svg>
  </div>

  <div class="txt">
    <div class="eyebrow"><span id="dot"></span>MATERNAL &amp; FETAL SIGNAL TECHNOLOGY</div>
    <h1>CTG Signal Analyzer</h1>
    <p class="sous">Plateforme intelligente de visualisation et d'analyse des signaux cardiaques fœtaux et des contractions utérines.</p>
    <div class="chips"><span class="chip">FHR</span><span class="chip">Contractions</span><span class="chip">FFT</span><span class="chip">Temps-fréquence</span></div>
  </div>
</div>

<script>
(function(){
  var BPM = __BPM__, T = 60 / BPM;
  var hero = document.getElementById('hero'), cv = document.getElementById('cv'),
      ctx = cv.getContext('2d'), heart = document.getElementById('heart'),
      halo = document.getElementById('halo'), hud = document.getElementById('hud'),
      dot = document.getElementById('dot');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var W, H, hx, hy, hs, baseY, amp, speed, ripples = [], lastBeat = null;

  function layout(){
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = hero.clientWidth; H = hero.clientHeight;
    cv.width = W * dpr; cv.height = H * dpr;
    cv.style.width = W + 'px'; cv.style.height = H + 'px';
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    hs = Math.max(70, Math.min(150, W * 0.19, H * 0.40));
    hx = W * (W < 560 ? 0.80 : 0.78); hy = H * 0.37;
    baseY = H * 0.83; amp = H * 0.15; speed = Math.max(110, W * 0.17);
    var items = [[heart, hs, hs * 0.925], [halo, hs * 3.1, hs * 3.1], [hud, hs * 1.95, hs * 1.95]];
    items.forEach(function(it){
      it[0].style.left = hx + 'px'; it[0].style.top = hy + 'px';
      it[0].style.width = it[1] + 'px'; it[0].style.height = it[2] + 'px';
    });
  }

  // Battement ECG : ondes P, QRS, T (pic R à la phase 0.30)
  function g(x, m, s){ var d = x - m; return Math.exp(-(d * d) / (2 * s * s)); }
  function ecg(t){
    var p = ((t / T) % 1 + 1) % 1;
    var y = 0.13 * g(p, 0.17, 0.028) - 0.12 * g(p, 0.275, 0.007) + 1.0 * g(p, 0.30, 0.0085)
          - 0.26 * g(p, 0.325, 0.009) + 0.30 * g(p, 0.55, 0.05);
    return y + 0.012 * Math.sin(t * 37) + 0.01 * Math.sin(t * 2.3);
  }
  // Intensité du battement du coeur : "lub" au pic R, "dub" avec l'onde T
  function pulse(dt){
    return Math.exp(-dt / 0.10) + 0.55 * Math.exp(-Math.pow((dt - 0.25 * T) / 0.045, 2));
  }

  function drawRipples(now){
    ripples = ripples.filter(function(r){ return now - r < 0.95; });
    ripples.forEach(function(t0){
      var k = (now - t0) / 0.95;
      ctx.beginPath();
      ctx.arc(hx, hy, hs * 0.5 + k * hs * 1.25, 0, 6.2832);
      ctx.strokeStyle = 'rgba(255,90,140,' + (0.55 * (1 - k)).toFixed(3) + ')';
      ctx.lineWidth = 2; ctx.stroke();
    });
  }

  function drawECG(now){
    ctx.fillStyle = 'rgba(255,61,119,.035)';
    ctx.fillRect(0, baseY - amp * 1.3, W, amp * 2);
    ctx.setLineDash([2, 8]); ctx.lineWidth = 1;
    ctx.strokeStyle = 'rgba(255,61,119,.28)';
    ctx.beginPath(); ctx.moveTo(hx, baseY); ctx.lineTo(W - 14, baseY); ctx.stroke();
    ctx.strokeStyle = 'rgba(56,189,248,.30)';
    ctx.beginPath(); ctx.moveTo(hx, hy + hs * 0.55); ctx.lineTo(hx, baseY + amp * 0.9); ctx.stroke();
    ctx.setLineDash([]);

    var grad = ctx.createLinearGradient(0, 0, hx, 0);
    grad.addColorStop(0, 'rgba(255,61,119,0)');
    grad.addColorStop(.35, 'rgba(255,61,119,.6)');
    grad.addColorStop(1, 'rgba(255,110,155,1)');
    var grad2 = ctx.createLinearGradient(0, 0, hx, 0);
    grad2.addColorStop(0, 'rgba(255,230,240,0)');
    grad2.addColorStop(1, 'rgba(255,235,243,.95)');

    function chemin(){
      ctx.beginPath();
      for (var x = 14; x <= hx; x += 1.5){
        var y = baseY - ecg(now - (hx - x) / speed) * amp;
        if (x === 14) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
    }
    ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    chemin(); ctx.strokeStyle = grad; ctx.shadowColor = 'rgba(255,45,111,.95)';
    ctx.shadowBlur = 18; ctx.lineWidth = 3.4; ctx.stroke();
    ctx.shadowBlur = 0;
    chemin(); ctx.strokeStyle = grad2; ctx.lineWidth = 1.3; ctx.stroke();

    var yh = baseY - ecg(now) * amp;
    ctx.beginPath(); ctx.arc(hx, yh, 4.2, 0, 6.2832);
    ctx.fillStyle = '#fff'; ctx.shadowColor = '#ff2d6f'; ctx.shadowBlur = 22; ctx.fill();
    ctx.shadowBlur = 0;

    ctx.fillStyle = 'rgba(186,230,253,.6)';
    ctx.font = '11px ui-monospace, Consolas, monospace';
    ctx.fillText('ECG  (animation décorative)', 34, H - 18);
  }

  function updateHeart(now){
    var dt = (((now / T - 0.30) % 1) + 1) % 1 * T;
    var p = pulse(dt), pc = Math.min(p, 1);
    var flot = Math.sin(now * 1.3) * 5, rot = Math.sin(now * 0.9) * 2.2;
    heart.style.transform = 'translate(-50%,-50%) translateY(' + flot + 'px) rotate(' + rot + 'deg) scale(' + (1 + 0.17 * p) + ')';
    heart.style.filter = 'drop-shadow(0 0 ' + (10 + 26 * pc) + 'px rgba(255,45,111,' + (0.55 + 0.4 * pc) + '))';
    halo.style.opacity = 0.45 + 0.55 * pc;
    halo.style.transform = 'translate(-50%,-50%) translateY(' + flot + 'px) scale(' + (1 + 0.25 * p) + ')';
    dot.style.transform = 'scale(' + (1 + 0.9 * pc) + ')';
    dot.style.opacity = 0.6 + 0.4 * pc;
  }

  function frame(ts){
    var now = ts / 1000;
    var beat = Math.floor(now / T - 0.30);
    if (lastBeat !== null && beat !== lastBeat) ripples.push(now);
    lastBeat = beat;
    ctx.clearRect(0, 0, W, H);
    drawRipples(now); drawECG(now); updateHeart(now);
    if (!reduce) requestAnimationFrame(frame);
  }

  layout();
  window.addEventListener('resize', function(){ layout(); if (reduce) frame(performance.now()); });
  requestAnimationFrame(frame);
})();
</script>
</body></html>"""


def afficher_hero(bpm=BPM_ANIMATION, hauteur=HAUTEUR_HERO):
    """Bandeau animé (cœur + ECG synchronisés) ; bandeau statique de secours en cas d'échec."""
    html = HERO_HTML.replace("__BPM__", str(int(bpm))).replace("__VERSION__", DESIGN_VERSION)
    try:
        components.html(html, height=hauteur)
    except Exception:
        st.markdown(HERO_SECOURS, unsafe_allow_html=True)


# =========================================================================== APPLICATION (logique d'origine inchangée)
st.set_page_config(page_title="CTG Signal Analyzer", page_icon="👶", layout="wide")
C.appliquer_theme()
st.markdown(CSS, unsafe_allow_html=True)   # après appliquer_theme pour que le nouveau design prime

afficher_hero()

st.info(
    "Projet pédagogique de traitement du signal. "
)

# --------------------------------------------------------------------------- Dépôt du fichier
fichiers = st.file_uploader("Déposez un enregistrement CTG : CSV, TXT, Excel, ou PhysioNet (.hea + .dat ensemble)",
                            type=["csv", "txt", "tsv", "dat", "hea", "xlsx", "xls"], accept_multiple_files=True)
if not fichiers:
    st.markdown(ETAPES_HTML, unsafe_allow_html=True)   # écran d'accueil : les 3 étapes
    st.stop()
try:
    df, nom = C.lire_fichiers(fichiers)
except ValueError as e:
    st.error(f"❌ {e}")
    st.stop()

AUCUNE, INDEX = "(aucune)", "(index des échantillons)"
st.sidebar.header("Colonnes")
g_t, g_f, g_u = C.deviner_colonnes(df)
cols = list(df.columns)
col_t = st.sidebar.selectbox("Temps", [INDEX] + cols, index=cols.index(g_t) + 1 if g_t else 0)
col_f = st.sidebar.selectbox("Rythme cardiaque (FHR)", cols, index=cols.index(g_f) if g_f else 0)
col_u = st.sidebar.selectbox("Contractions (UC)", [AUCUNE] + cols, index=cols.index(g_u) + 1 if g_u else 0)
unite = st.sidebar.selectbox("Unité du temps", ["auto", "s", "min", "ms"])
fs_def = st.sidebar.number_input("Fréquence d'échantillonnage sans colonne temps (Hz)", 0.1, 100.0, 4.0, 0.5)

try:
    ctx = C.construire_contexte(df, None if col_t == INDEX else col_t, col_f, None if col_u == AUCUNE else col_u,
                                nom, unite_temps=unite, fs_defaut=fs_def)
except ValueError as e:
    st.error(f"❌ {e}")
    st.stop()
for a in ctx.avertissements:
    st.warning(a)


def executer(fonction):
    """Une section en erreur n'empêche pas les autres de s'afficher."""
    try:
        fonction(ctx)
    except Exception as e:
        st.error(f"Cette section a rencontré un problème : {e}")
        with st.expander("Détails techniques"):
            st.exception(e)


# --------------------------------------------------------------------------- Synthèse
def synthese(ctx):
    r1, r2, r3 = P1.resultats(ctx), P2.resultats(ctx), P3.resultats(ctx)
    st.caption(f"Fichier : {ctx.nom}")
    c = st.columns(4)
    c[0].metric("Durée", f"{ctx.duree_s / 60:.1f} min")
    c[1].metric("Signal FHR disponible", f"{r1['disponibilite']:.1f} %")
    c[2].metric("Ligne de base", f"{r1['baseline']:.0f} BPM")
    c[3].metric("Contractions", r1["n_contr"] if ctx.uc is not None else "—")
    st.subheader("Indicateurs")
    st.dataframe(pd.DataFrame(r1["indicateurs"], columns=["Indicateur", "Mesure", "Repère usuel", "Position"]),
                 width="stretch", hide_index=True)
    if ctx.uc is None:
        return
    st.subheader("Période des contractions")
    periodes = {"FFT de l'UC": 1 / r2["f_dom_uc"] if r2["f_dom_uc"] else None,
                "Autocorrélation de l'UC": r3["periode_auto_uc_s"],
                "Détection de pics": r1["periode_contr_s"]}
    st.dataframe(pd.DataFrame({"Méthode": list(periodes),
                               "Période (min)": [None if v is None else round(v / 60, 2) for v in periodes.values()]}),
                 width="stretch", hide_index=True)
    vals = [v for v in periodes.values() if v]
    if len(vals) >= 2:
        ecart = (max(vals) - min(vals)) / (sum(vals) / len(vals))
        if ecart <= 0.15:
            st.success(f"Méthodes concordantes (écart {100 * ecart:.0f} %) : période ≈ {sum(vals) / len(vals) / 60:.1f} min.")
        else:
            st.warning(f"Méthodes divergentes (écart {100 * ecart:.0f} %) : contractions irrégulières ou seuils à ajuster.")
    if r3["tau_s"] is not None:
        st.subheader("Relation FHR / UC")
        sens = "baisse" if r3["coef"] < 0 else "monte"
        ordre = "après" if r3["tau_s"] > 0 else "avant"
        st.markdown(f"- Corrélation croisée : coefficient **{r3['coef']:+.2f}**, le FHR {sens} quand l'UC augmente, "
                    f"environ **{abs(r3['tau_s']):.0f} s {ordre}** l'UC.")
        dec = r1["decalages_dec"]
        if dec:
            st.markdown(f"- {len(dec)} décélération(s) associées à une contraction, décalage moyen **{sum(dec) / len(dec):+.0f} s**.")


# --------------------------------------------------------------------------- Onglets
onglets = st.tabs([" Synthèse", " Signal et événements", " Fréquences", " FHR et contractions", " Temps-fréquence"])
for onglet, fonction in zip(onglets, (synthese, P1.afficher, P2.afficher, P3.afficher, P4.afficher)):
    with onglet:
        executer(fonction)

st.caption("Outil d'aide à l'analyse du signal ")
