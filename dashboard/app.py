"""
Customer Segmentation Dashboard  v4.0
======================================
Aesthetic : Editorial Minimal
Palette   : Cream #FFFDF2  ·  Black #000000  ·  Accents
Author    : Shyam
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import joblib, os

st.set_page_config(
    page_title="Customer Segmentation",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ══════════════════════════════════════════════════════════════════════
# GLOBAL CSS  —  Cream + Black editorial theme
# ══════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:wght@700&family=Space+Grotesk:wght@500;600;700&display=swap');

/* ── Reset ── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html, body, [class*="css"] { font-family: "Inter", sans-serif; }

/* ── Main canvas : Cream ── */
.stApp { background: #FFFDF2 !important; }
.block-container { padding: 2rem 3rem 4rem 3rem !important; max-width: 1400px; }

/* ════════════════════════════════════
   SIDEBAR  —  80% dark grey
════════════════════════════════════ */
[data-testid="stSidebar"] {
    background: #1A1A1A !important;  /* 80% darkness */
    border-right: none !important;
}
[data-testid="stSidebar"] * { color: #A0A0A0 !important; }
[data-testid="stSidebar"] input,
[data-testid="stSidebar"] select {
    background: #2A2A2A !important;
    border-color: #444444 !important;
    color: #CCCCCC !important;
    border-radius: 8px !important;
}
[data-testid="stSidebar"] .stSlider > div > div > div {
    background: #444444 !important;
}

/* Sidebar brand */
.sb-brand {
    padding: 2rem 1.2rem 1.5rem;
    border-bottom: 1px solid #2A2A2A;
    margin-bottom: 0.8rem;
}
.sb-monogram {
    width: 44px; height: 44px; border-radius: 12px;
    background: #FFFDF2; display: flex; align-items: center;
    justify-content: center; font-size: 1.3rem;
    margin-bottom: 1rem;
}
.sb-title {
    font-family: "Space Grotesk", sans-serif;
    font-size: 0.95rem; font-weight: 700;
    color: #FFFDF2 !important; letter-spacing: -0.01em;
    display: block; margin-bottom: 0.2rem;
}
.sb-sep {
    height: 1px; background: #2A2A2A; margin: 1.2rem 0 0.8rem;
}
.sb-nav-label {
    font-size: 0.6rem; font-weight: 700;
    letter-spacing: 0.18em; text-transform: uppercase;
    color: #555555 !important;
    padding: 0.6rem 0 0.35rem 0.1rem;
    display: block;
}
[data-testid="stSidebar"] .stRadio label {
    color: #888888 !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    padding: 0.25rem 0 !important;
}
[data-testid="stSidebar"] .stRadio label:hover { color: #FFFDF2 !important; }
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stSlider label { color: #666666 !important; font-size: 0.75rem !important; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: #555555 !important; }

/* ════════════════════════════════════
   PAGE HERO  —  dark grey with better contrast
════════════════════════════════════ */
.hero {
    background: #1A1A1A;  /* 80% darkness */
    border-radius: 20px;
    padding: 3rem 3.5rem;
    margin-bottom: 2rem;
    position: relative; overflow: hidden;
}
.hero-eyebrow {
    font-family: "Space Grotesk", sans-serif;
    font-size: 0.65rem; font-weight: 700;
    letter-spacing: 0.2em; text-transform: uppercase;
    color: #888888; margin-bottom: 1rem;
    display: flex; align-items: center; gap: 0.6rem;
}
.hero-eyebrow::before {
    content: "";
    display: inline-block; width: 24px; height: 1px; background: #666666;
}
.hero-title {
    font-family: "Playfair Display", serif;
    font-size: 3rem; font-weight: 700;
    color: #FFFDF2; line-height: 1.1;
    margin-bottom: 0.3rem; letter-spacing: -0.02em;
}
.hero-title-accent { color: #FFFDF2; opacity: 0.35; }
.hero-sub {
    font-size: 0.88rem; color: #AAAAAA;  /* increased contrast */
    line-height: 1.7; max-width: 500px; margin-top: 0.8rem;
}
.hero-pills {
    display: flex; gap: 0.6rem; flex-wrap: wrap; margin-top: 1.5rem;
}
.hero-pill {
    background: transparent; border: 1px solid #444444;
    border-radius: 6px; padding: 0.3rem 0.8rem;
    font-size: 0.72rem; color: #888888; font-weight: 500;
}
.hero-pill strong { color: #BBBBBB; font-weight: 600; }
.hero-corner {
    position: absolute; right: 3rem; top: 50%;
    transform: translateY(-50%);
    font-size: 5rem; opacity: 0.06; line-height: 1;
    font-family: "Playfair Display", serif; color: #FFFDF2;
    pointer-events: none;
}

/* ════════════════════════════════════
   KPI CARDS  —  dark grey
════════════════════════════════════ */
.kcard {
    background: #1A1A1A;  /* 80% darkness */
    border-radius: 16px;
    padding: 1.6rem 1.2rem 1.4rem;
    text-align: left;
    position: relative; overflow: hidden;
    transition: transform 0.2s;
    height: 100%;
}
.kcard:hover { transform: translateY(-2px); }
.kcard-num {
    font-family: "Playfair Display", serif;
    font-size: 2.2rem; font-weight: 700;
    color: #FFFDF2; line-height: 1; margin-bottom: 0.5rem;
}
.kcard-lbl {
    font-size: 0.68rem; font-weight: 700;
    text-transform: uppercase; letter-spacing: 0.12em;
    color: #888888;
}
.kcard-icon {
    position: absolute; right: 1.2rem; top: 1.2rem;
    font-size: 1.1rem; opacity: 0.25;
}
.kcard-accent {
    position: absolute; bottom: 0; left: 0; right: 0;
    height: 2px;
}

/* ════════════════════════════════════
   SECTION HEADER
════════════════════════════════════ */
.sec-hdr {
    font-family: "Space Grotesk", sans-serif;
    font-size: 1rem; font-weight: 700;
    color: #000000; letter-spacing: -0.01em;
    display: flex; align-items: center; gap: 0.5rem;
    margin: 2.2rem 0 1rem; padding-bottom: 0.7rem;
    border-bottom: 2px solid #000000;
}
.sec-hdr-icon { font-size: 0.95rem; }

/* ════════════════════════════════════
   CONTENT CARD  (cream with border)
════════════════════════════════════ */
.cc {
    background: #FFFDF2;
    border: 1.5px solid #E8E6DC;
    border-radius: 16px;
    padding: 1.5rem 1.6rem;
    margin-bottom: 1rem;
}

/* ════════════════════════════════════
   PERSONA CARDS
════════════════════════════════════ */
.pcard {
    background: #FFFDF2;
    border: 1.5px solid #E8E6DC;
    border-radius: 16px;
    padding: 1.5rem 1.8rem;
    margin-bottom: 0.85rem;
    border-left: 5px solid;
    transition: box-shadow 0.2s, transform 0.2s;
}
.pcard:hover {
    box-shadow: 0 6px 24px rgba(0,0,0,0.08);
    transform: translateX(3px);
}
.pcard-name {
    font-family: "Space Grotesk", sans-serif;
    font-size: 1rem; font-weight: 700;
    margin-bottom: 0.35rem;
}
.pcard-desc { font-size: 0.83rem; color: #555555; line-height: 1.6; margin-bottom: 0.45rem; }
.pcard-strat { font-size: 0.77rem; color: #888888; margin-bottom: 0.6rem; }
.pcard-stats { display: flex; gap: 1.4rem; flex-wrap: wrap; margin-top: 0.2rem; }
.ps-val {
    font-family: "Space Grotesk", sans-serif;
    font-size: 1.15rem; font-weight: 700;
}
.ps-lbl { font-size: 0.62rem; text-transform: uppercase; letter-spacing: 0.08em; color: #888888; margin-top: 0.1rem; }
.tag {
    display: inline-block;
    border: 1px solid #D8D6CC;
    border-radius: 5px;
    padding: 0.1rem 0.45rem;
    font-size: 0.65rem; color: #888888; margin: 0.15rem 0.1rem 0 0;
    font-weight: 500; letter-spacing: 0.04em;
}

/* ════════════════════════════════════
   QUICK-STATS LIST (home page)
════════════════════════════════════ */
.qs-row {
    display: flex; align-items: center; gap: 0.8rem;
    padding: 0.6rem 0; border-bottom: 1px solid #F0EEE3;
}
.qs-dot { width: 8px; height: 8px; border-radius: 50%; flex-shrink: 0; }
.qs-name { flex: 1; font-size: 0.84rem; color: #333333; font-weight: 500; }
.qs-count {
    font-family: "Space Grotesk", sans-serif;
    font-size: 0.95rem; font-weight: 700; min-width: 40px; text-align: right;
}
.qs-pct { font-size: 0.68rem; color: #888888; font-weight: 400; }
.qs-meta { font-size: 0.72rem; color: #AAAAAA; min-width: 90px; text-align: right; }

/* ════════════════════════════════════
   PREDICT — empty state
════════════════════════════════════ */
.pred-empty {
    text-align: center; padding: 4rem 2rem;
    border: 2px dashed #D8D6CC; border-radius: 16px;
    background: #FFFDF2;
}
.pred-empty-icon { font-size: 3rem; opacity: 0.2; margin-bottom: 1rem; }
.pred-empty-text { font-size: 0.9rem; color: #888888; line-height: 1.6; }

/* ════════════════════════════════════
   PREDICT — result card
════════════════════════════════════ */
.pred-result {
    border-radius: 16px; padding: 2rem 1.8rem;
    border: 2px solid; text-align: center;
    margin-bottom: 1rem;
}
.pred-emoji { font-size: 3rem; margin-bottom: 0.5rem; }
.pred-name {
    font-family: "Playfair Display", serif;
    font-size: 1.6rem; font-weight: 700;
    margin-bottom: 0.5rem;
}
.pred-desc { font-size: 0.85rem; color: #555555; line-height: 1.6; max-width: 340px; margin: 0 auto 1rem; }
.pred-rule { border: none; border-top: 1px solid #E8E6DC; margin: 1rem 0; }
.pred-strat { font-size: 0.78rem; color: #888888; }

/* ════════════════════════════════════
   INSIGHT BOX  —  dark grey
════════════════════════════════════ */
.ibox {
    background: #1A1A1A;  /* 80% darkness */
    border-radius: 12px;
    padding: 1.1rem 1.4rem;
    margin-top: 0.8rem;
}
.ibox p { font-size: 0.82rem; color: #AAAAAA; margin: 0; line-height: 1.65; }
.ibox strong { color: #FFFDF2; }

/* ════════════════════════════════════
   DIVIDER
════════════════════════════════════ */
.cdiv { height: 1px; background: #E8E6DC; margin: 1.2rem 0; }

/* ════════════════════════════════════
   STREAMLIT WIDGET OVERRIDES
════════════════════════════════════ */
.stSelectbox > label, .stSlider > label,
.stRadio > label, .stMultiSelect > label {
    font-size: 0.78rem !important; font-weight: 600 !important;
    color: #333333 !important; text-transform: uppercase;
    letter-spacing: 0.06em !important;
}
div[data-testid="stSelectbox"] > div > div,
div[data-testid="stMultiSelect"] > div > div {
    border: 1.5px solid #D8D6CC !important;
    border-radius: 10px !important;
    background: #FFFDF2 !important;
}
.stButton > button {
    background: #1A1A1A !important;  /* was #000000 */
    color: #FFFDF2 !important; font-weight: 600 !important;
    border: none !important; border-radius: 10px !important;
    padding: 0.6rem 1.5rem !important; font-size: 0.88rem !important;
    width: 100% !important; letter-spacing: 0.02em !important;
    transition: opacity 0.18s !important;
}
.stButton > button:hover { opacity: 0.75 !important; }
.stDownloadButton > button {
    background: #1A1A1A !important;  /* was #000000 */
    color: #FFFDF2 !important; font-weight: 600 !important;
    border: 1.5px solid #1A1A1A !important;
    border-radius: 10px !important; width: 100% !important;
}
[data-testid="stDataFrame"] {
    border-radius: 12px !important;
    border: 1.5px solid #E8E6DC !important;
    overflow: hidden !important;
}
.stAlert { border-radius: 12px !important; }
button[data-baseweb="tab"] {
    font-size: 0.82rem !important; font-weight: 600 !important;
    color: #888888 !important; letter-spacing: 0.04em !important;
}
button[data-baseweb="tab"][aria-selected="true"] {
    color: #000000 !important;
    border-bottom-color: #000000 !important;
}

/* ════════════════════════════════════
   MOBILE RESPONSIVE
════════════════════════════════════ */
@media (max-width: 768px) {
    .block-container { padding: 1rem 1rem 3rem !important; }
    .hero { padding: 2rem 1.5rem !important; }
    .hero-title { font-size: 2rem !important; }
    .hero-corner { display: none !important; }
    .pcard-stats { gap: 0.8rem !important; }
    .kcard-num { font-size: 1.7rem !important; }
}
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════
# CONSTANTS
# ══════════════════════════════════════════════════════════════════════
CLUSTER_PERSONAS = {
    0: {"name":"💼 Middle-Ground Regulars","short":"Regulars",
        "desc":"Balanced income and spending — the mall's reliable backbone.",
        "detail":"These customers visit regularly and spend moderately. They respond well to membership rewards, seasonal sales, and personalised offers that make them feel valued.",
        "strategy":"Launch a tiered loyalty program. Offer early access to sales and birthday perks.",
        "tags":["Loyalty","Regulars","Stable","Mid-Income"],"color":"#B45309","bg":"#FFFBEB"},
    1: {"name":"🏆 Premium Buyers","short":"Premium",
        "desc":"High income AND high spending — your dream customers.",
        "detail":"These high-value customers prioritise quality, exclusivity, and seamless experiences over price. They are the most profitable segment to retain.",
        "strategy":"VIP memberships, exclusive product launches, concierge shopping, premium event invites.",
        "tags":["VIP","High-Value","Premium","Luxury"],"color":"#0369A1","bg":"#F0F9FF"},
    2: {"name":"🔥 Aspirational Spenders","short":"Aspirational",
        "desc":"Low income but high spending — young, trend-driven shoppers.",
        "detail":"Likely younger customers who spend beyond their income due to social influence. They are impulse buyers who respond to limited-time deals and FOMO.",
        "strategy":"BNPL options, flash sales, influencer campaigns, social-proof promotions.",
        "tags":["Youth","Impulse","Trendy","Social"],"color":"#7C3AED","bg":"#FAF5FF"},
    3: {"name":"💰 Cautious High-Earners","short":"Cautious",
        "desc":"High income but low spending — selective and value-driven.",
        "detail":"Wealthy but restrained. They need a strong value proposition before opening their wallets. Trust, quality and ROI messaging resonates deeply.",
        "strategy":"Premium quality messaging, ROI-based offers, exclusive previews, trust signals.",
        "tags":["Selective","Wealthy","Value","Trust"],"color":"#047857","bg":"#F0FDF4"},
    4: {"name":"📦 Budget Shoppers","short":"Budget",
        "desc":"Low income and low spending — highly price-sensitive.",
        "detail":"Price is the primary purchase driver. They respond to clearance events and bundle deals. Purchase frequency can be high when clear value is visible.",
        "strategy":"Clearance events, bundle deals, everyday low prices, referral incentives.",
        "tags":["Price-Sensitive","Deals","Budget","Value"],"color":"#B91C1C","bg":"#FEF2F2"},
}

COLORS = {0:"#B45309",1:"#0369A1",2:"#7C3AED",3:"#047857",4:"#B91C1C"}
CSEQ   = list(COLORS.values())

# Plotly — cream theme
_B  = dict(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
           font=dict(color="#555555", family="Inter"),
           margin=dict(t=20, b=30, l=10, r=10))
_AX = dict(gridcolor="#F0EEE3", zerolinecolor="#E8E6DC",
           color="#AAAAAA", showgrid=True, zeroline=False)
_LG = dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#666666", size=11),
           bordercolor="rgba(0,0,0,0)")

def L(**kw):
    d = {**_B}
    d["xaxis"]  = kw.pop("xaxis",  _AX)
    d["yaxis"]  = kw.pop("yaxis",  _AX)
    d["legend"] = kw.pop("legend", _LG)
    d.update(kw); return d

def LN(**kw):
    d = {**_B}
    d["legend"] = kw.pop("legend", _LG)
    d.update(kw); return d

# ── UI Helpers ────────────────────────────────────────────────────────
def sh(text, icon=""):
    st.markdown(
        f'<div class="sec-hdr"><span class="sec-hdr-icon">{icon}</span>{text}</div>',
        unsafe_allow_html=True)

def divider():
    st.markdown('<div class="cdiv"></div>', unsafe_allow_html=True)

def hero(eyebrow, title, subtitle, pills: dict, corner=""):
    pills_html = "".join([f'<span class="hero-pill"><strong>{k}:</strong> {v}</span>' for k,v in pills.items()])
    st.markdown(f"""<div class="hero">
<div class="hero-eyebrow">{eyebrow}</div>
<div class="hero-title">{title}</div>
<div class="hero-sub">{subtitle}</div>
<div class="hero-pills">{pills_html}</div>
<div class="hero-corner">{corner}</div>
</div>""", unsafe_allow_html=True)

def kpi_row(cards):
    cols = st.columns(len(cards))
    for col, (icon, val, lbl, accent) in zip(cols, cards):
        with col:
            st.markdown(f"""<div class="kcard">
<div class="kcard-icon">{icon}</div>
<div class="kcard-num">{val}</div>
<div class="kcard-lbl">{lbl}</div>
<div class="kcard-accent" style="background:{accent};"></div>
</div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════
# DATA & MODEL
# ══════════════════════════════════════════════════════════════════════
@st.cache_data
def load_data():
    for p in ["../reports/customer_segments.csv","reports/customer_segments.csv",
              os.path.join(os.path.dirname(__file__),"..","reports","customer_segments.csv")]:
        if os.path.exists(p): return pd.read_csv(p)
    np.random.seed(42); n = 200
    df = pd.DataFrame({
        "CustomerID": range(1,n+1),
        "Gender": np.random.choice(["Male","Female"], n),
        "Age": np.random.randint(18,70, n),
        "Annual Income (k$)": np.random.randint(15,140, n),
        "Spending Score (1-100)": np.random.randint(1,100, n),
        "Cluster": np.random.randint(0,5, n),
    })
    df["Customer Type"] = df["Cluster"].map(lambda c: CLUSTER_PERSONAS[c]["name"])
    return df

@st.cache_resource
def load_model():
    for p in ["../models/kmeans_model.pkl","models/kmeans_model.pkl",
              os.path.join(os.path.dirname(__file__),"..","models","kmeans_model.pkl")]:
        if os.path.exists(p): return joblib.load(p)
    return None

df_raw   = load_data()
ml_model = load_model()

if "Cluster" not in df_raw.columns and "Customer Type" in df_raw.columns:
    inv = {v["name"]:k for k,v in CLUSTER_PERSONAS.items()}
    df_raw["Cluster"] = df_raw["Customer Type"].map(inv).fillna(0).astype(int)

df_raw["Persona"]      = df_raw["Cluster"].map(lambda c: CLUSTER_PERSONAS.get(c,{}).get("name","?"))
df_raw["PersonaShort"] = df_raw["Cluster"].map(lambda c: CLUSTER_PERSONAS.get(c,{}).get("short","?"))
df_raw["Income Bucket"] = pd.cut(df_raw["Annual Income (k$)"],
    bins=[0,30,60,90,140], labels=["<30k","30–60k","60–90k","90k+"])

# ══════════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""<div class="sb-brand">
<div class="sb-monogram">🎯</div>
<span class="sb-title">Customer Segmentation</span>
</div>""", unsafe_allow_html=True)

    st.markdown('<span class="sb-nav-label">Navigate</span>', unsafe_allow_html=True)
    page = st.radio("nav", [
        "🏠  Home",
        "📊  Overview",
        "🔍  Segments",
        "🤖  Predict",
        "📈  Analytics",
        "📋  Data",
    ], label_visibility="collapsed")

    st.markdown('<div class="sb-sep"></div>', unsafe_allow_html=True)
    st.markdown('<span class="sb-nav-label">Filters</span>', unsafe_allow_html=True)

    genders = ["All"] + sorted(df_raw["Gender"].dropna().unique().tolist())
    sel_gender = st.selectbox("Gender", genders)
    amin, amax = int(df_raw["Age"].min()), int(df_raw["Age"].max())
    sel_age = st.slider("Age Range", amin, amax, (amin, amax))
    copts = {"All Clusters": -1, **{CLUSTER_PERSONAS[c]["name"]:c for c in sorted(df_raw["Cluster"].unique())}}
    sel_cn = st.selectbox("Segment", list(copts.keys()))
    sel_c  = copts[sel_cn]

    st.markdown(f"<p style='font-size:0.68rem;color:#222;text-align:center;margin-top:1.5rem;'>{len(df_raw)} records loaded</p>", unsafe_allow_html=True)

# Apply filters
df = df_raw.copy()
if sel_gender != "All": df = df[df["Gender"] == sel_gender]
df = df[(df["Age"] >= sel_age[0]) & (df["Age"] <= sel_age[1])]
if sel_c != -1: df = df[df["Cluster"] == sel_c]


# ══════════════════════════════════════════════════════════════════════
# PAGE — HOME
# ══════════════════════════════════════════════════════════════════════
if page == "🏠  Home":

    hero(
        "Customer Intelligence",
        "Know Your Customers,\nShape Your Strategy.",
        "KMeans clustering reveals 5 distinct customer personas from the Mall Customers dataset — enabling precision targeting, smarter campaigns, and measurable revenue growth.",
        {"Algorithm":"KMeans Clustering", "Dataset":"Mall Customers", "Clusters":"5 Segments", "Stack":"Python · Sklearn · Streamlit"},
        corner="§"
    )

    kpi_row([
        ("👥", f"{len(df_raw):,}",   "Total Customers",   "#B45309"),
        ("🎂", f"{df_raw['Age'].mean():.1f}", "Avg Age", "#0369A1"),
        ("💵", f"${df_raw['Annual Income (k$)'].mean():.0f}k", "Avg Income", "#047857"),
        ("🛍️", f"{df_raw['Spending Score (1-100)'].mean():.1f}", "Avg Spending Score", "#7C3AED"),
        ("🎯", "5",  "Segments",      "#B91C1C"),
        ("⚧",  f"{(df_raw['Gender']=='Female').mean()*100:.0f}%", "Female Customers", "#B45309"),
    ])

    divider()
    col_l, col_r = st.columns([1,1], gap="large")

    with col_l:
        sh("Segment Snapshot", "◉")
        counts = df_raw.groupby("Persona").size().reset_index(name="n")
        fig = px.pie(counts, names="Persona", values="n",
                     color_discrete_sequence=CSEQ, hole=0.62)
        fig.update_layout(**LN(height=320, showlegend=True,
            legend=dict(orientation="v", font=dict(size=10,color="#666666"),
                        bgcolor="rgba(0,0,0,0)")))
        fig.update_traces(textinfo="percent", textfont_size=11,
                          marker=dict(line=dict(color="#FFFDF2", width=3)))
        st.plotly_chart(fig, use_container_width=True)

    with col_r:
        sh("Segments at a Glance", "≡")
        for cid, p in CLUSTER_PERSONAS.items():
            sub = df_raw[df_raw["Cluster"]==cid]
            n   = len(sub); pct = n/len(df_raw)*100
            ai  = sub["Annual Income (k$)"].mean() if n else 0
            sp  = sub["Spending Score (1-100)"].mean() if n else 0
            st.markdown(f"""<div class="qs-row">
<div class="qs-dot" style="background:{p['color']};"></div>
<div class="qs-name">{p['name']}</div>
<div class="qs-count" style="color:{p['color']};">{n} <span class="qs-pct">({pct:.0f}%)</span></div>
<div class="qs-meta">${ai:.0f}k · {sp:.0f}pts</div>
</div>""", unsafe_allow_html=True)

    divider()
    sh("Income vs Spending — Full Dataset", "◈")
    fig = px.scatter(df_raw, x="Annual Income (k$)", y="Spending Score (1-100)",
                     color="Persona", size="Age",
                     hover_data={"Age":True,"Gender":True,"CustomerID":True,"Persona":False},
                     color_discrete_sequence=CSEQ, opacity=0.80, size_max=18)
    fig.update_layout(**L(height=420, xaxis_title="Annual Income (k$)", yaxis_title="Spending Score"))
    fig.update_layout(title=None)
    fig.update_traces(marker=dict(line=dict(width=0.5,color="#FFFDF2")))
    st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════
# PAGE — OVERVIEW
# ══════════════════════════════════════════════════════════════════════
elif page == "📊  Overview":

    hero("Data Overview", "Distribution &\nCorrelation Analysis.",
         "Interactive exploration of the filtered customer dataset across age, income, spending, and gender dimensions.",
         {"Customers": f"{len(df):,}", "Charts":"6 Visualisations"})

    kpi_row([
        ("👥", f"{len(df):,}",  "Filtered Customers", "#0369A1"),
        ("🎂", f"{df['Age'].mean():.1f}", "Avg Age", "#7C3AED"),
        ("💵", f"${df['Annual Income (k$)'].mean():.0f}k", "Avg Income", "#047857"),
        ("🛍️", f"{df['Spending Score (1-100)'].mean():.1f}", "Avg Spending", "#B45309"),
    ])
    divider()

    r1l, r1r = st.columns([3,2], gap="large")
    with r1l:
        sh("Income vs Spending Bubble Map", "◈")
        fig = px.scatter(df, x="Annual Income (k$)", y="Spending Score (1-100)",
                         color="Persona", size="Age",
                         hover_data={"Age":True,"Gender":True,"CustomerID":True,"Persona":False},
                         color_discrete_sequence=CSEQ, opacity=0.82, size_max=18)
        fig.update_layout(**L(height=380, xaxis_title="Annual Income (k$)", yaxis_title="Spending Score"))
        fig.update_layout(title=None)
        fig.update_traces(marker=dict(line=dict(width=0.5,color="#FFFDF2")))
        st.plotly_chart(fig, use_container_width=True)

    with r1r:
        sh("Age Distribution", "◉")
        fig = px.histogram(df, x="Age", nbins=22,
                           color_discrete_sequence=["#000000"], marginal="rug")
        fig.update_layout(**L(height=380, xaxis_title="Age", yaxis_title="Count", bargap=0.06))
        fig.update_layout(title=None)
        fig.update_traces(marker_line_width=0, opacity=0.85)
        st.plotly_chart(fig, use_container_width=True)

    r2a, r2b, r2c = st.columns(3, gap="large")
    with r2a:
        sh("Gender Split", "⚧")
        gc = df["Gender"].value_counts().reset_index(); gc.columns=["Gender","Count"]
        fig = px.bar(gc, x="Gender", y="Count", color="Gender", text="Count",
                     color_discrete_map={"Male":"#000000","Female":"#888888"})
        fig.update_layout(**L(height=300, showlegend=False, xaxis_title="", yaxis_title="Customers"))
        fig.update_layout(title=None)
        fig.update_traces(textposition="outside", textfont_color="#000000", marker_line_width=0)
        st.plotly_chart(fig, use_container_width=True)

    with r2b:
        sh("Spending by Segment", "◑")
        fig = px.box(df, x="PersonaShort", y="Spending Score (1-100)",
                     color="Persona", color_discrete_sequence=CSEQ, points="outliers")
        fig.update_layout(**L(height=300, xaxis_title="", yaxis_title="Spending Score",
                              showlegend=False,
                              xaxis=dict(tickangle=-22,gridcolor="#F0EEE3",color="#AAAAAA")))
        fig.update_layout(title=None)
        st.plotly_chart(fig, use_container_width=True)

    with r2c:
        sh("Segment Share", "◎")
        counts = df.groupby("Persona").size().reset_index(name="n")
        fig = px.pie(counts, names="Persona", values="n",
                     color_discrete_sequence=CSEQ, hole=0.6)
        fig.update_layout(**LN(height=300, showlegend=False))
        fig.update_traces(textinfo="label+percent", textfont_size=9,
                          marker=dict(line=dict(color="#FFFDF2",width=2)))
        st.plotly_chart(fig, use_container_width=True)

    r3l, r3r = st.columns([1,1], gap="large")
    with r3l:
        sh("Correlation Heatmap", "⊞")
        num  = ["Age","Annual Income (k$)","Spending Score (1-100)"]
        corr = df[num].corr()
        fig  = go.Figure(go.Heatmap(
            z=corr.values, x=corr.columns.tolist(), y=corr.index.tolist(),
            colorscale=[[0,"#F0EEE3"],[0.5,"#888888"],[1,"#000000"]],
            text=corr.round(2).values, texttemplate="%{text}",
            textfont=dict(color="#FFFDF2",size=14), showscale=False, xgap=3, ygap=3))
        fig.update_layout(**LN(height=280))
        st.plotly_chart(fig, use_container_width=True)

    with r3r:
        sh("Income Distribution (Violin)", "◗")
        fig = px.violin(df, x="PersonaShort", y="Annual Income (k$)",
                        color="Persona", color_discrete_sequence=CSEQ, box=True, points=False)
        fig.update_layout(**L(height=280, xaxis_title="", yaxis_title="Annual Income (k$)", showlegend=False))
        fig.update_layout(title=None)
        st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════
# PAGE — SEGMENTS
# ══════════════════════════════════════════════════════════════════════
elif page == "🔍  Segments":

    hero("Segment Analysis", "Five Personas,\nOne Clear Picture.",
         "Deep dive into each customer archetype — behavioral patterns, strategic opportunities, and comparative cluster analysis.",
         {"Personas":"5 Clusters", "View":"Strategy + Radar"})

    sh("Customer Personas & Marketing Strategies", "◉")
    for cid, p in CLUSTER_PERSONAS.items():
        sub = df_raw[df_raw["Cluster"]==cid]
        n   = len(sub); pct = n/len(df_raw)*100 if len(df_raw) else 0
        ai  = sub["Annual Income (k$)"].mean() if n else 0
        sp  = sub["Spending Score (1-100)"].mean() if n else 0
        ag  = sub["Age"].mean() if n else 0
        fem = (sub["Gender"]=="Female").mean()*100 if n else 0
        tags = "".join([f'<span class="tag">{t}</span>' for t in p["tags"]])
        stats = [
            (f"{n}", f"Customers ({pct:.0f}%)"),
            (f"${ai:.0f}k", "Avg Income"),
            (f"{sp:.0f}", "Avg Spending"),
            (f"{ag:.0f}", "Avg Age"),
            (f"{fem:.0f}%", "Female"),
        ]
        stats_html = "".join([f"""<div style="text-align:center;min-width:56px;">
<div class="ps-val" style="color:{p['color']};">{v}</div>
<div class="ps-lbl">{l}</div></div>""" for v,l in stats])

        st.markdown(f"""<div class="pcard" style="border-left-color:{p['color']};background:{p['bg']};">
<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:1.2rem;flex-wrap:wrap;">
<div style="flex:1;min-width:220px;">
<div class="pcard-name" style="color:{p['color']};">{p['name']}</div>
<div class="pcard-desc">{p['detail']}</div>
<div class="pcard-strat">💡 {p['strategy']}</div>
<div>{tags}</div>
</div>
<div class="pcard-stats">{stats_html}</div>
</div></div>""", unsafe_allow_html=True)

    divider()
    rr1, rr2 = st.columns([1,1], gap="large")

    with rr1:
        sh("Multi-Attribute Radar", "◎")
        cats = ["Income","Spending","Youth","Female %","Size"]
        fig  = go.Figure()
        for cid, p in CLUSTER_PERSONAS.items():
            sub = df_raw[df_raw["Cluster"]==cid]
            if not len(sub): continue
            vals = [
                sub["Annual Income (k$)"].mean()/140*100,
                sub["Spending Score (1-100)"].mean(),
                max(0,100-(sub["Age"].mean()-18)/(70-18)*100),
                (sub["Gender"]=="Female").mean()*100,
                len(sub)/len(df_raw)*100,
            ]
            vals += [vals[0]]
            fig.add_trace(go.Scatterpolar(
                r=vals, theta=cats+[cats[0]], fill="toself", name=p["short"],
                line=dict(color=p["color"],width=2),
                fillcolor=p["color"], opacity=0.1))
        fig.update_layout(**LN(height=380, showlegend=True,
            polar=dict(bgcolor="rgba(255,253,242,0.9)",
                radialaxis=dict(visible=True, range=[0,100],
                    gridcolor="#E8E6DC", color="#AAAAAA", tickfont=dict(size=9)),
                angularaxis=dict(gridcolor="#E8E6DC", color="#333333"))))
        st.plotly_chart(fig, use_container_width=True)

    with rr2:
        sh("Gender Distribution per Segment", "⚧")
        gdf = df_raw.groupby(["PersonaShort","Gender"]).size().reset_index(name="Count")
        fig = px.bar(gdf, x="PersonaShort", y="Count", color="Gender",
                     barmode="stack", text_auto=True,
                     color_discrete_map={"Male":"#000000","Female":"#888888"})
        fig.update_layout(**L(height=380, xaxis_title="", yaxis_title="Customers",
                              xaxis=dict(tickangle=-20,gridcolor="#F0EEE3",color="#AAAAAA")))
        fig.update_layout(title=None)
        fig.update_traces(marker_line_width=0, textfont_size=9, textfont_color="#FFFDF2")
        st.plotly_chart(fig, use_container_width=True)

    sh("Income vs Spending — by Gender", "◈")
    facet_df = df_raw.copy()
    facet_df["Persona"] = facet_df["Cluster"].map(lambda c: CLUSTER_PERSONAS.get(c,{}).get("name","?"))
    fig = px.scatter(facet_df, x="Annual Income (k$)", y="Spending Score (1-100)",
                     color="Persona", facet_col="Gender",
                     color_discrete_sequence=CSEQ, opacity=0.75)
    fig.update_layout(**L(height=360)); fig.update_layout(title=None)
    st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════
# PAGE — PREDICT
# ══════════════════════════════════════════════════════════════════════
elif page == "🤖  Predict":

    hero("ML Predictor", "Which Segment\nDoes This Customer Belong To?",
         "Enter a customer profile and the KMeans model instantly classifies them into one of five segments — with strategy recommendations and a similarity search.",
         {"Model":"KMeans", "Fallback":"Rule-Based"})

    col_in, col_out = st.columns([1,1], gap="large")

    with col_in:
        sh("Customer Profile", "◉")
        inp_age = st.slider("Age", 18, 70, 30)
        inp_inc = st.slider("Annual Income (k$)", 15, 140, 60)
        inp_spd = st.slider("Spending Score (1–100)", 1, 100, 50)
        inp_gen = st.radio("Gender", ["Male","Female"], horizontal=True)
        go_btn  = st.button("→  Predict Segment", use_container_width=True)

    with col_out:
        sh("Prediction", "◎")
        if go_btn:
            feats = np.array([[inp_inc, inp_spd, inp_age]])
            if ml_model is not None:
                pred = int(ml_model.predict(feats)[0])
            else:
                if   inp_inc>=70 and inp_spd>=60: pred=1
                elif inp_inc< 45 and inp_spd>=60: pred=2
                elif inp_inc>=70 and inp_spd< 45: pred=3
                elif inp_inc< 45 and inp_spd< 45: pred=4
                else: pred=0

            p = CLUSTER_PERSONAS[pred]
            tags_html = "".join([f'<span class="tag">{t}</span>' for t in p["tags"]])
            st.markdown(f"""<div class="pred-result" style="border-color:{p['color']};background:{p['bg']};">
<div class="pred-emoji">{p['name'].split()[0]}</div>
<div class="pred-name" style="color:{p['color']};">{" ".join(p["name"].split()[1:])}</div>
<div class="pred-desc">{p['detail']}</div>
<hr class="pred-rule">
<div class="pred-strat">💡 {p['strategy']}</div>
<div style="margin-top:0.8rem;">{tags_html}</div>
</div>""", unsafe_allow_html=True)

            # Gauges
            fig_g = make_subplots(1,3,specs=[[{"type":"indicator"},{"type":"indicator"},{"type":"indicator"}]])
            for idx,(val,lbl,clr,rng) in enumerate([
                (inp_inc,"Income (k$)","#0369A1",[0,140]),
                (inp_spd,"Spending",   "#7C3AED",[0,100]),
                (inp_age,"Age",        "#047857",[18,70])]):
                fig_g.add_trace(go.Indicator(mode="gauge+number",value=val,
                    title={"text":lbl,"font":{"color":"#888888","size":11}},
                    number={"font":{"color":clr,"size":20}},
                    gauge={"axis":{"range":rng,"tickcolor":"#E8E6DC"},
                           "bar":{"color":clr},"bgcolor":"#FFFDF2","bordercolor":"#E8E6DC",
                           "steps":[{"range":rng,"color":"#F0EEE3"}]}),row=1,col=idx+1)
            fig_g.update_layout(paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#555555",family="Inter"),
                height=180, margin=dict(t=20,b=0,l=10,r=10))
            st.plotly_chart(fig_g, use_container_width=True)

            sh("Most Similar Real Customers", "◈")
            dist = ((df_raw["Annual Income (k$)"]-inp_inc)**2 +
                    (df_raw["Spending Score (1-100)"]-inp_spd)**2 +
                    (df_raw["Age"]-inp_age)**2)**0.5
            top5 = df_raw.loc[dist.nsmallest(5).index,
                ["CustomerID","Gender","Age","Annual Income (k$)","Spending Score (1-100)","Persona"]
            ].reset_index(drop=True)
            top5.index += 1
            st.dataframe(top5, use_container_width=True)
        else:
            st.markdown("""<div class="pred-empty">
<div class="pred-empty-icon">🤖</div>
<div class="pred-empty-text">Adjust the sliders on the left<br>and click <strong>→ Predict Segment</strong></div>
</div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════
# PAGE — ANALYTICS
# ══════════════════════════════════════════════════════════════════════
elif page == "📈  Analytics":

    hero("Advanced Analytics", "Deeper Patterns,\nStronger Decisions.",
         "Income bucketing, age cohort analysis, and spending tier intelligence — each with a data-driven business insight.",
         {"Tabs":"3 Views","Charts":"6 Charts"})

    tab1, tab2, tab3 = st.tabs(["  💰  Income Analysis  ","  🎂  Age Patterns  ","  🛍️  Spending Intelligence  "])

    with tab1:
        t1l, t1r = st.columns([1,1], gap="large")
        with t1l:
            sh("Customers per Income Bracket", "◉")
            bkt = df_raw.groupby(["Income Bucket","Persona"],observed=True).size().reset_index(name="Count")
            fig = px.bar(bkt, x="Income Bucket", y="Count", color="Persona",
                         barmode="stack", color_discrete_sequence=CSEQ)
            fig.update_layout(**L(height=340, xaxis_title="Income Range", yaxis_title="Customers"))
            fig.update_layout(title=None); fig.update_traces(marker_line_width=0)
            st.plotly_chart(fig, use_container_width=True)
        with t1r:
            sh("Avg Spending vs Income Bracket", "◈")
            bkt2 = df_raw.groupby("Income Bucket",observed=True)["Spending Score (1-100)"].mean().reset_index()
            bkt2.columns = ["Bucket","Avg Spending"]
            fig  = px.line(bkt2, x="Bucket", y="Avg Spending",
                           markers=True, color_discrete_sequence=["#000000"])
            fig.update_layout(**L(height=340, xaxis_title="Income Range", yaxis_title="Avg Spending Score"))
            fig.update_layout(title=None)
            fig.update_traces(line=dict(width=2.5),
                              marker=dict(size=10,color="#000000",line=dict(width=2,color="#FFFDF2")))
            st.plotly_chart(fig, use_container_width=True)
        st.markdown("""<div class="ibox"><p>💡 <strong>Key Insight:</strong> The 30–60k income bracket holds the most customers. Spending score does not rise linearly with income — Aspirational Spenders (low income) frequently outspend Cautious High-Earners.</p></div>""", unsafe_allow_html=True)

    with tab2:
        t2l, t2r = st.columns([1,1], gap="large")
        with t2l:
            sh("Age vs Income by Segment", "◉")
            fig = px.scatter(df_raw, x="Age", y="Annual Income (k$)",
                             color="Persona", size="Spending Score (1-100)",
                             color_discrete_sequence=CSEQ, opacity=0.80, size_max=16)
            fig.update_layout(**L(height=340, xaxis_title="Age", yaxis_title="Annual Income (k$)"))
            fig.update_layout(title=None)
            fig.update_traces(marker=dict(line=dict(width=0.5,color="#FFFDF2")))
            st.plotly_chart(fig, use_container_width=True)
        with t2r:
            sh("Age Group Distribution", "◈")
            df_raw["Age Group"] = pd.cut(df_raw["Age"],
                bins=[0,25,35,45,55,100],
                labels=["18–25","26–35","36–45","46–55","55+"])
            ag_df = df_raw.groupby(["Age Group","Persona"],observed=True).size().reset_index(name="Count")
            fig   = px.bar(ag_df, x="Age Group", y="Count", color="Persona",
                           barmode="group", color_discrete_sequence=CSEQ)
            fig.update_layout(**L(height=340, xaxis_title="Age Group", yaxis_title="Customers"))
            fig.update_layout(title=None); fig.update_traces(marker_line_width=0)
            st.plotly_chart(fig, use_container_width=True)
        st.markdown("""<div class="ibox"><p>💡 <strong>Key Insight:</strong> The 26–35 age group dominates the Premium and Aspirational segments. Budget Shoppers skew older (45+), suggesting price sensitivity rises with age at lower income levels.</p></div>""", unsafe_allow_html=True)

    with tab3:
        t3l, t3r = st.columns([1,1], gap="large")
        with t3l:
            sh("Spending Score Distribution", "◉")
            fig = px.histogram(df_raw, x="Spending Score (1-100)", color="Persona",
                               barmode="overlay", nbins=25,
                               color_discrete_sequence=CSEQ, opacity=0.65)
            fig.update_layout(**L(height=340, xaxis_title="Spending Score", yaxis_title="Count", bargap=0.04))
            fig.update_layout(title=None); fig.update_traces(marker_line_width=0)
            st.plotly_chart(fig, use_container_width=True)
        with t3r:
            sh("Spending Tier Breakdown", "◈")
            df_raw["Spend Tier"] = pd.cut(df_raw["Spending Score (1-100)"],
                bins=[0,33,66,100], labels=["Low (0–33)","Mid (34–66)","High (67–100)"])
            st_df = df_raw.groupby(["Spend Tier","Persona"],observed=True).size().reset_index(name="Count")
            fig   = px.bar(st_df, x="Spend Tier", y="Count", color="Persona",
                           barmode="stack", color_discrete_sequence=CSEQ)
            fig.update_layout(**L(height=340, xaxis_title="Spending Tier", yaxis_title="Customers"))
            fig.update_layout(title=None); fig.update_traces(marker_line_width=0)
            st.plotly_chart(fig, use_container_width=True)
        st.markdown("""<div class="ibox"><p>💡 <strong>Key Insight:</strong> High-spending tiers are dominated by Premium Buyers and Aspirational Spenders. Upselling mid-tier customers into high-tier experiences represents the largest untapped revenue opportunity.</p></div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════
# PAGE — DATA
# ══════════════════════════════════════════════════════════════════════
elif page == "📋  Data":

    hero("Data Explorer", "Every Record,\nEvery Insight.",
         "Browse, filter and export the fully labelled customer dataset. Includes cluster summary statistics and descriptive analysis.",
         {"Records":f"{len(df_raw)}", "Columns":f"{len(df_raw.columns)}"})

    kpi_row([
        ("📋", f"{len(df):,}",  "Rows Shown",     "#000000"),
        ("📊", f"{len(df.columns)}", "Columns",   "#000000"),
        ("♂️", f"{(df['Gender']=='Male').mean()*100:.0f}%", "Male", "#000000"),
        ("🛍️", f"{df['Spending Score (1-100)'].mean():.1f}", "Avg Spending", "#000000"),
    ])
    divider()

    sh("Filterable Dataset", "◉")
    all_cols  = df.columns.tolist()
    def_cols  = [c for c in ["CustomerID","Gender","Age","Annual Income (k$)","Spending Score (1-100)","Persona"] if c in all_cols]
    show_cols = st.multiselect("Columns to display", options=all_cols, default=def_cols)
    disp      = df[show_cols] if show_cols else df
    grad      = [c for c in ["Annual Income (k$)","Spending Score (1-100)","Age"] if c in disp.columns]
    try:
        st.dataframe(disp.style.background_gradient(subset=grad, cmap="Greys"),
                     use_container_width=True, height=400)
    except:
        st.dataframe(disp, use_container_width=True, height=400)

    dl1, dl2 = st.columns(2)
    with dl1:
        st.download_button("⬇  Download Filtered CSV",
            df.to_csv(index=False).encode(), "filtered.csv","text/csv", use_container_width=True)
    with dl2:
        st.download_button("⬇  Download Full Dataset",
            df_raw.to_csv(index=False).encode(), "full.csv","text/csv", use_container_width=True)

    divider()
    sh("Cluster Summary Statistics", "≡")
    summ = df_raw.groupby("Cluster").agg(
        Customers=("CustomerID","count"),
        Avg_Income=("Annual Income (k$)","mean"),
        Avg_Spending=("Spending Score (1-100)","mean"),
        Avg_Age=("Age","mean"),
        Female_Pct=("Gender",lambda x:(x=="Female").mean()*100),
    ).round(1).reset_index()
    summ.insert(0,"Segment",summ["Cluster"].map(lambda c:CLUSTER_PERSONAS.get(c,{}).get("name","?")))
    summ.drop(columns=["Cluster"], inplace=True)
    summ.columns = ["Segment","Customers","Avg Income ($k)","Avg Spending","Avg Age","Female %"]
    st.dataframe(summ, use_container_width=True, hide_index=True)

    divider()
    sh("Descriptive Statistics", "◈")
    st.dataframe(df[["Age","Annual Income (k$)","Spending Score (1-100)"]].describe().round(2),
                 use_container_width=True)