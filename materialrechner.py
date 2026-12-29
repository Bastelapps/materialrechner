
import os, subprocess, sys
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation
import streamlit as st
import streamlit.components.v1 as components

if __name__ == "__main__" and os.environ.get("STREAMLIT_GESTARTET") != "1":
    os.environ["STREAMLIT_GESTARTET"] = "1"
    subprocess.run([sys.executable, "-m", "streamlit", "run", __file__])
    sys.exit()

st.set_page_config(page_title="Materialrechner", page_icon="🧊", layout="centered")

st.markdown("""
<style>
:root {color-scheme: light !important;}
header[data-testid="stHeader"], footer, div[data-testid="stToolbar"], div[data-testid="stDecoration"] {display: none !important;}
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {background-color: #eaedf2 !important; color: #000000 !important;}
.block-container {max-width: 440px !important; padding: 0.2rem 0.35rem !important;}
div[data-testid="stVerticalBlockBorderWrapper"] {background: #ffffff !important; border: 1.5px solid #94a3b8 !important; border-radius: 13px !important; padding: 0.35rem 0.45rem !important;}
div[data-testid="stVerticalBlock"] {gap: 0.14rem !important;}
div[data-testid="stHorizontalBlock"] {display: flex !important; flex-direction: row !important; flex-wrap: nowrap !important; gap: 0.3rem !important; margin: 0 !important;}
div[data-testid="stHorizontalBlock"] > div[data-testid="column"],
div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {flex: 1 1 0% !important; min-width: 0 !important; width: auto !important;}
div[data-testid="stSelectbox"], div[data-testid="stTextInput"] {margin-bottom: 0.1rem !important;}
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {min-height: 2.05rem !important; background: #f8fafc !important; border: 1.5px solid #94a3b8 !important; border-radius: 7px !important; padding: 0 0.4rem !important;}
div[data-testid="stSelectbox"] div[data-baseweb="select"] * {font-weight: 800 !important; font-size: 0.98rem !important; color: #000000 !important;}
div[data-testid="stTextInput"] label {min-height: 0 !important; margin: 0 0 0.05rem 0 !important; padding: 0 !important;}
div[data-testid="stTextInput"] label p {font-weight: 700 !important; color: #0f172a !important; font-size: 0.82rem !important; line-height: 1.1 !important; white-space: nowrap !important;}
div[data-testid="stTextInput"] div[data-baseweb="input"] {height: 2.05rem !important; min-height: 2.05rem !important;}
div[data-testid="stTextInput"] input {font-size: 1.1rem !important; font-weight: 800 !important; font-variant-numeric: tabular-nums !important; background: #f8fafc !important; border: 1.5px solid #94a3b8 !important; border-radius: 7px !important; padding: 0.12rem 0.45rem !important; color: #000000 !important; -webkit-text-fill-color: #000000 !important;}
div[data-testid="stTextInput"] input:focus {border-color: #2563eb !important; background: #eff6ff !important;}
div.stButton > button {min-height: 2.15rem !important; height: 2.15rem !important; border-radius: 8px !important; border: 1.5px solid #64748b !important; background: #e2e8f0 !important; padding: 0 !important; margin: 0 !important;}
div.stButton > button p {font-size: 1.15rem !important; font-weight: 800 !important; font-variant-numeric: tabular-nums !important; color: #000000 !important; line-height: 1.1 !important;}
div.stButton > button:hover, div.stButton > button:active {background: #cbd5e1 !important; border-color: #334155 !important;}
.zeile {padding: 0.5rem 0.65rem !important; border-radius: 8px !important; font-weight: 800 !important; font-variant-numeric: tabular-nums !important; font-size: 0.98rem !important; line-height: 1.35 !important; color: #000000 !important; border: 1.5px solid #64748b !important; margin: 0.4rem 0 !important; display: block !important;}
.z-grau1 {background: #e2e8f0 !important; margin-top: 0.5rem !important;}
.z-weiss {background: #ffffff !important;}
.z-grau2 {background: #cbd5e1 !important; margin-bottom: 0.5rem !important;}
.tasten-rahmen {border-top: 1px solid #cbd5e1; padding-top: 0.22rem; margin-top: 0.08rem;}
div[data-testid="stCaptionContainer"] p {font-size: 0.72rem !important; line-height: 1.15 !important; margin-top: 0.15rem !important;}
</style>
""", unsafe_allow_html=True)

components.html("""
<script>
const doc = window.parent.document;
const svg = "<svg xmlns='http://w3.org' viewBox='0 0 192 192'><rect width='192' height='192' rx='42' fill='%232563eb'/><text x='96' y='136' font-size='116' text-anchor='middle'>🧊</text></svg>";
const iconUrl = "data:image/svg+xml," + svg;
doc.querySelectorAll('link[rel*="icon"], link[rel="manifest"]').forEach(el => el.remove());
['icon', 'apple-touch-icon'].forEach(rel => {
    const l = doc.createElement('link');
    l.rel = rel;
    l.href = iconUrl;
    doc.head.appendChild(l);
});
const manifest = {
    name: "Materialrechner",
    short_name: "Materialrechner",
    start_url: window.parent.location.href,
    display: "standalone",
    background_color: "#eaedf2",
    theme_color: "#2563eb",
    icons: [{ src: iconUrl, sizes: "192x192", type: "image/svg+xml" }]
};
const mLink = doc.createElement('link');
mLink.rel = 'manifest';
mLink.href = 'data:application/manifest+json,' + encodeURIComponent(JSON.stringify(manifest));
doc.head.appendChild(mLink);
</script>
""", height=0)




def zu_dec(txt):
    s = str(txt or "").strip().replace(",", ".")
    try:
        d = Decimal(s)
        return d if d >= 0 else Decimal("0")
    except InvalidOperation:
        return Decimal("0")

def fmt_de(wert, stellen=3):
    m = "0." + ("0" * stellen) if stellen > 0 else "0"
    g = Decimal(str(wert)).quantize(Decimal(m), rounding=ROUND_HALF_UP)
    return f"{g:,.{stellen}f}".replace(",", "X").replace(".", ",").replace("X", ".")

def fmt_stk(wert):
    return f"{int(Decimal(str(wert)).quantize(Decimal('1'), rounding=ROUND_HALF_UP)):,}".replace(",", ".")

if "f_focus" not in st.session_state:
    st.session_state.f_focus = "b"
if "ueberschreiben" not in st.session_state:
    st.session_state.ueberschreiben = True

def set_focus(key):
    st.session_state.f_focus = key
    st.session_state.ueberschreiben = True

def richtung_wechsel():
    for k in ["s", "z3", "ws3", "ps", "z2", "ws2", "wm2", "ls", "z1", "ws1", "wl1"]:
        st.session_state[k] = ""
    st.session_state.ueberschreiben = True

def taste_klick(btn):
    fk = st.session_state.f_focus
    akt = st.session_state.get(fk, "")
    if btn == "⌫":
        st.session_state[fk] = akt[:-1]
        st.session_state.ueberschreiben = False
    else:
        if st.session_state.ueberschreiben:
            st.session_state[fk] = btn
            st.session_state.ueberschreiben = False
        else:
            st.session_state[fk] = akt + btn

def alles_loeschen():
    for k in ["b", "h", "l", "s", "z3", "ws3", "pb", "pl", "ps", "z2", "ws2", "wm2", "ll", "ls", "z1", "ws1", "wl1"]:
        st.session_state[k] = ""
    st.session_state.ueberschreiben = True

with st.container(border=True):
    m1, m2 = st.columns(2)
    art = m1.selectbox("Material", ["🧊 Kubikmeter (m³)", "🟫 Quadratmeter (m²)", "📏 Laufmeter (lfm)"], label_visibility="collapsed")
    richtung = m2.selectbox("Richtung", ["➡️ Vorwärts", "⬅️ Rückwärts"], label_visibility="collapsed", on_change=richtung_wechsel)

    if art.startswith("🧊"):
        c1, c2 = st.columns(2)
        b = zu_dec(c1.text_input("1. Breite (mm)", placeholder="z. B. 120", key="b", on_change=set_focus, args=("b",)))
        h = zu_dec(c2.text_input("2. Höhe (mm)", placeholder="z. B. 160", key="h", on_change=set_focus, args=("h",)))
        c3, c4 = st.columns(2)
        l = zu_dec(c3.text_input("3. Länge (mm)", placeholder="z. B. 4000", key="l", on_change=set_focus, args=("l",)))
        v1 = (b / 1000) * (h / 1000) * (l / 1000)
        if richtung.startswith("➡️"):
            stk = zu_dec(c4.text_input("4. Stückzahl", placeholder="z. B. 10", key="s", on_change=set_focus, args=("s",)))
            ges, gueltige = v1 * stk, ["b", "h", "l", "s", "ws3"]
        else:
            ges = zu_dec(c4.text_input("4. Gegebene m³", placeholder="z. B. 1,500", key="z3", on_change=set_focus, args=("z3",)))
            stk, gueltige = ((ges / v1) if v1 > 0 else Decimal("0")), ["b", "h", "l", "z3", "ws3"]

        ws = zu_dec(st.text_input("Kommt weg: Stück", placeholder="z. B. 2", key="ws3", on_change=set_focus, args=("ws3",)))
        weg = v1 * ws
        rest, rest_stk = max(Decimal("0"), ges - weg), max(Decimal("0"), stk - ws)
        st.markdown(f'<div class="zeile z-grau1">Gesamt: {fmt_de(ges)} m³ | {fmt_stk(stk)} Stk. | 1 Stk: {fmt_de(v1)} m³</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="zeile z-weiss">Kommt weg: − {fmt_de(weg)} m³ | {fmt_stk(ws)} Stk.</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="zeile z-grau2">Rest: {fmt_de(rest)} m³ | {fmt_stk(rest_stk)} Stk.</div>', unsafe_allow_html=True)


    elif art.startswith("🟫"):
        c1, c2 = st.columns(2)
        b = zu_dec(c1.text_input("1. Breite (mm)", placeholder="z. B. 625", key="pb", on_change=set_focus, args=("pb",)))
        l = zu_dec(c2.text_input("2. Länge (mm)", placeholder="z. B. 2050", key="pl", on_change=set_focus, args=("pl",)))
        f1 = (b / 1000) * (l / 1000)
        if richtung.startswith("➡️"):
            stk = zu_dec(st.text_input("3. Stückzahl", placeholder="z. B. 12", key="ps", on_change=set_focus, args=("ps",)))
            ges, gueltige = f1 * stk, ["pb", "pl", "ps", "ws2", "wm2"]
        else:
            ges = zu_dec(st.text_input("3. Gegebene m²", placeholder="z. B. 25,500", key="z2", on_change=set_focus, args=("z2",)))
            stk, gueltige = ((ges / f1) if f1 > 0 else Decimal("0")), ["pb", "pl", "z2", "ws2", "wm2"]

        w1, w2 = st.columns(2)
        ws = zu_dec(w1.text_input("Kommt weg: Stück", placeholder="z. B. 3", key="ws2", on_change=set_focus, args=("ws2",)))
        wm = zu_dec(w2.text_input("Oder m² weg", placeholder="z. B. 2,500", key="wm2", on_change=set_focus, args=("wm2",)))
        weg = wm if wm > 0 else (f1 * ws)
        rest = max(Decimal("0"), ges - weg)
        rest_stk = (rest / f1) if f1 > 0 else max(Decimal("0"), stk - ws)
        st.markdown(f'<div class="zeile z-grau1">Gesamt: {fmt_de(ges)} m² | {fmt_stk(stk)} Stk. | 1 Stk: {fmt_de(f1)} m²</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="zeile z-weiss">Kommt weg: − {fmt_de(weg)} m² | {fmt_stk((weg / f1) if f1 > 0 else ws)} Stk.</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="zeile z-grau2">Rest: {fmt_de(rest)} m² | {fmt_stk(rest_stk)} Stk.</div>', unsafe_allow_html=True)

    else:
        c1, c2 = st.columns(2)
        l = zu_dec(c1.text_input("1. Einzellänge (mm)", placeholder="z. B. 3000", key="ll", on_change=set_focus, args=("ll",)))
        l1 = l / 1000
        if richtung.startswith("➡️"):
            stk = zu_dec(c2.text_input("2. Stückzahl", placeholder="z. B. 15", key="ls", on_change=set_focus, args=("ls",)))
            ges, gueltige = l1 * stk, ["ll", "ls", "ws1", "wl1"]
        else:
            ges = zu_dec(c2.text_input("2. Gegebene lfm", placeholder="z. B. 45,000", key="z1", on_change=set_focus, args=("z1",)))
            stk, gueltige = ((ges / l1) if l1 > 0 else Decimal("0")), ["ll", "z1", "ws1", "wl1"]

        w1, w2 = st.columns(2)
        ws = zu_dec(w1.text_input("Kommt weg: Stück", placeholder="z. B. 4", key="ws1", on_change=set_focus, args=("ws1",)))
        wl = zu_dec(w2.text_input("Oder lfm weg", placeholder="z. B. 6,500", key="wl1", on_change=set_focus, args=("wl1",)))
        weg = wl if wl > 0 else (l1 * ws)
        rest = max(Decimal("0"), ges - weg)
        rest_stk = (rest / l1) if l1 > 0 else max(Decimal("0"), stk - ws)
        st.markdown(f'<div class="zeile z-grau1">Gesamt: {fmt_de(ges)} lfm | {fmt_stk(stk)} Stk. | 1 Stk: {fmt_de(l1)} lfm</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="zeile z-weiss">Kommt weg: − {fmt_de(weg)} lfm | {fmt_stk((weg / l1) if l1 > 0 else ws)} Stk.</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="zeile z-grau2">Rest: {fmt_de(rest)} lfm | {fmt_stk(rest_stk)} Stk.</div>', unsafe_allow_html=True)

    if st.session_state.f_focus not in gueltige:
        st.session_state.f_focus = gueltige[0]

    st.markdown('<div class="tasten-rahmen"></div>', unsafe_allow_html=True)
    for r, row in enumerate([["7", "8", "9"], ["4", "5", "6"], ["1", "2", "3"], [",", "0", "⌫"]]):
        cols = st.columns(3)
        for c, btn in enumerate(row):
            cols[c].button(btn, key=f"k_{r}_{c}", on_click=taste_klick, args=(btn,), use_container_width=True)

    b1, b2 = st.columns(2)
    b1.button("✅ Berechnen", use_container_width=True)
    b2.button("🗑️ Alles löschen", on_click=alles_loeschen, use_container_width=True)

components.html("""
<script>
const doc = window.parent.document;
doc.querySelectorAll('div[data-testid="stTextInput"] input').forEach(e => {
    e.setAttribute('inputmode', 'none');
    if (!e.dataset.selBound) {
        e.dataset.selBound = "1";
        e.addEventListener('focus', () => setTimeout(() => e.select(), 10));
    }
});
const iconSvg = "data:image/svg+xml,<svg xmlns='http://w3.org' viewBox='0 0 100 100'><rect width='100' height='100' rx='22' fill='%232563eb'/><text x='50' y='72' font-size='62' text-anchor='middle'>🧊</text></svg>";
doc.querySelectorAll('link[rel*="icon"]').forEach(l => l.href = iconSvg);
if (!doc.querySelector('link[rel="apple-touch-icon"]')) {
    const link = doc.createElement('link');
    link.rel = 'apple-touch-icon';
    link.href = iconSvg;
    doc.head.appendChild(link);
}
</script>
""", height=0)

st.caption("⚖️ 100 % kostenlos – Alle Angaben ohne Gewähr (bitte vor Zuschnitt prüfen) | Lokal ohne API-Key | Lizenzen: Python (PSF), Streamlit (Apache-2.0).")
