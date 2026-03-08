# ─────────────────────────────────────────────
# app.py  —  BlogAI  |  Run: streamlit run app.py
# Auther : Nikita Omase
# ─────────────────────────────────────────────

import streamlit as st
from huggingface_hub import InferenceClient
from urllib.parse import quote
import json
import re

# ── Import from your other files ──────────────


from dotenv import load_dotenv
import os

load_dotenv()

hugging_api_key = os.getenv("hugging_api_key")
from config import (
    MODEL_ID, MAX_TOKENS, TEMPERATURE, MAX_SEEN_AVOID,
    TYPE_STYLES, SEARCH_URLS,
    INTEREST_OPTIONS, PROFESSION_OPTIONS, READING_LEVEL_OPTIONS,
    DEFAULT_INTERESTS, DEFAULT_PROFESSION, DEFAULT_LEVEL_INDEX,
)

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title = "BlogAI — AI Curated Reads",
    page_icon  = "📖",
    layout     = "wide",
)

# ─────────────────────────────────────────────
# CSS / DESIGN
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=DM+Sans:wght@400;500;600;700&family=DM+Mono:wght@400;500&display=swap');

:root {
  --cream:  #F6F1E9;
  --card:   #FFFDF8;
  --amber:  #C8922A;
  --ink:    #1C1710;
  --muted:  #7A6A52;
  --border: rgba(200,146,42,0.18);
}

*, *::before, *::after { box-sizing: border-box; }

html, body, [class*="css"], .stApp {
  font-family: 'DM Sans', sans-serif !important;
  background-color: var(--cream) !important;
  color: var(--ink) !important;
}
.stApp {
  background:
    radial-gradient(ellipse 70% 40% at 95% 0%, rgba(200,146,42,.08) 0%, transparent 55%),
    var(--cream) !important;
}

/* Sidebar */
section[data-testid="stSidebar"] { background: #1C1710 !important; border-right: 1px solid rgba(200,146,42,.18) !important; }
section[data-testid="stSidebar"] .stMarkdown p,
section[data-testid="stSidebar"] .stMarkdown div,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] li { color: #D4C4A8 !important; }
section[data-testid="stSidebar"] label { font-family: 'DM Mono', monospace !important; font-size: 10px !important; letter-spacing: .14em !important; text-transform: uppercase !important; color: #7A6040 !important; font-weight: 500 !important; }
section[data-testid="stSidebar"] input,
section[data-testid="stSidebar"] [data-baseweb="select"] > div { background: rgba(255,255,255,.06) !important; border: 1px solid rgba(200,146,42,.22) !important; border-radius: 9px !important; color: #EDE0C8 !important; }
section[data-testid="stSidebar"] [data-baseweb="tag"] { background: rgba(200,146,42,.22) !important; border: 1px solid rgba(200,146,42,.4) !important; border-radius: 6px !important; color: #E8C87A !important; }

/* Button */
div.stButton > button { background: linear-gradient(135deg,#A07020 0%,#C8922A 60%,#E8A83E 100%) !important; color: #1C1710 !important; border: none !important; border-radius: 11px !important; font-family: 'DM Sans',sans-serif !important; font-weight: 700 !important; font-size: 15px !important; padding: 13px 0 !important; width: 100% !important; letter-spacing: .04em !important; box-shadow: 0 4px 20px rgba(200,146,42,.35) !important; transition: all .2s !important; }
div.stButton > button:hover { transform: translateY(-2px) !important; box-shadow: 0 8px 28px rgba(200,146,42,.5) !important; }

/* Masthead */
.masthead { padding: 28px 0 16px; border-bottom: 1.5px solid rgba(200,146,42,.15); margin-bottom: 4px; }
.mh-row   { display: flex; align-items: center; gap: 14px; margin-bottom: 5px; }
.logo     { font-family: 'Playfair Display', serif; font-size: clamp(30px,4vw,46px); font-weight: 900; color: var(--ink); letter-spacing: -.02em; line-height: 1; }
.logo-pill { font-family: 'DM Mono', monospace; font-size: 10px; letter-spacing: .18em; color: var(--amber); text-transform: uppercase; border: 1.5px solid var(--amber); border-radius: 6px; padding: 3px 9px; background: rgba(200,146,42,.08); }
.tagline  { font-size: 14px; color: var(--muted); }
.divider  { height: 1.5px; background: linear-gradient(90deg, rgba(200,146,42,.22), transparent); margin: 16px 0; }

/* Blog card */
.blog-row { display: flex; align-items: flex-start; background: var(--card); border: 1.5px solid var(--border); border-radius: 14px; overflow: hidden; margin-bottom: 14px; box-shadow: 0 2px 10px rgba(28,23,16,.05); transition: box-shadow .2s, border-color .2s; }
.blog-row:hover { box-shadow: 0 8px 28px rgba(28,23,16,.10); border-color: rgba(200,146,42,.35); }
.row-stripe  { width: 5px; flex-shrink: 0; }
.row-content { flex: 1; padding: 18px 22px 16px; display: flex; flex-direction: column; gap: 9px; }
.row-top     { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
.type-badge  { font-family: 'DM Mono', monospace; font-size: 9.5px; font-weight: 500; letter-spacing: .13em; text-transform: uppercase; padding: 3px 10px; border-radius: 99px; border: 1.5px solid; white-space: nowrap; }
.platform-badge { font-family: 'DM Mono', monospace; font-size: 9.5px; letter-spacing: .09em; text-transform: uppercase; color: var(--amber); background: rgba(200,146,42,.09); border: 1px solid rgba(200,146,42,.20); border-radius: 6px; padding: 2px 8px; }
.read-time   { font-family: 'DM Mono', monospace; font-size: 9.5px; color: var(--muted); background: rgba(122,106,82,.08); border: 1px solid rgba(122,106,82,.15); border-radius: 6px; padding: 2px 8px; }
.blog-title-link { font-family: 'Playfair Display', serif; font-size: 17.5px; font-weight: 700; color: var(--ink); line-height: 1.35; text-decoration: none; display: block; }
.blog-title-link:hover { color: var(--amber); text-decoration: underline; text-underline-offset: 3px; }
.author-line  { font-size: 12px; color: var(--muted); font-style: italic; }
.blog-summary { font-size: 13px; color: #6A5A42; line-height: 1.78; }
.takeaway-box { background: rgba(200,146,42,.07); border-left: 3px solid var(--amber); border-radius: 0 8px 8px 0; padding: 8px 12px; font-size: 12.5px; color: #8A6820; font-style: italic; }
.tags-row     { display: flex; flex-wrap: wrap; gap: 5px; margin-top: 2px; }
.tag-chip     { font-family: 'DM Mono', monospace; font-size: 10px; color: var(--amber); background: rgba(200,146,42,.08); border: 1px solid rgba(200,146,42,.20); border-radius: 5px; padding: 2px 8px; }

/* Empty state */
.empty-wrap  { text-align: center; padding: 80px 20px; }
.empty-icon  { font-size: 58px; margin-bottom: 16px; opacity: .4; }
.empty-title { font-family: 'Playfair Display', serif; font-size: 25px; font-weight: 700; color: #3D3020; margin-bottom: 8px; }
.empty-sub   { font-size: 14px; color: var(--muted); line-height: 1.75; }

/* Load more */
.load-more-wrap { text-align: center; padding: 28px 0 8px; }
.load-hint { font-family: 'DM Mono', monospace; font-size: 10.5px; color: rgba(122,106,82,.55); letter-spacing: .1em; margin-bottom: 12px; }

/* Sidebar how-it-works box */
.sb-how       { margin-top: 20px; padding: 14px 15px; background: rgba(200,146,42,.08); border: 1px solid rgba(200,146,42,.17); border-radius: 10px; }
.sb-how-title { font-family: 'DM Mono', monospace; font-size: 9.5px; letter-spacing: .15em; text-transform: uppercase; color: #C8922A; margin-bottom: 7px; }
.sb-how-body  { font-size: 12px; color: #8A7060; line-height: 1.85; }

/* Footer */
.footer { text-align: center; font-family: 'DM Mono', monospace; font-size: 10px; color: rgba(122,106,82,.40); padding: 36px 0 16px; letter-spacing: .07em; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# AI FUNCTIONS
# ─────────────────────────────────────────────
def build_prompt(interests, level, profession, seen_titles):
    """Build the prompt to send to the AI model."""
    avoid_block = ""
    if seen_titles:
        avoid_block = "Do NOT repeat these already shown titles:\n" + \
                      "\n".join(f"- {t}" for t in seen_titles[-MAX_SEEN_AVOID:])

    return f"""You are a professional blog curator for developers and tech enthusiasts.

Generate exactly 5 UNIQUE blog recommendations for:
- Interests: {', '.join(interests)}
- Reading level: {level}
- Profession / role: {profession}
{avoid_block}

Tailor the blogs specifically for a {profession}.

Respond with ONLY a valid JSON array. No markdown, no explanation, no extra text.
Each object must have exactly these keys:
  title, type, platform, author, read_time, summary, takeaway, tags

Rules:
- type: one of: Tutorial, Deep Dive, Career Advice, Project Showcase, Trend & News, Opinion
- platform: one of: Medium, Dev.to, Hashnode, freeCodeCamp, Towards Data Science, CSS-Tricks
- tags: array of 4 short strings
- summary: 2-3 sentences
- takeaway: 1 punchy sentence
- All 5 must cover DIFFERENT subtopics

Return ONLY the JSON array [ ... ]"""


def parse_blogs(raw):
    """Parse AI response into list of blog dicts."""
    text = raw.strip()
    text = re.sub(r"^```(?:json)?", "", text).strip()
    text = re.sub(r"```$", "", text).strip()
    match = re.search(r'\[.*\]', text, re.DOTALL)
    if not match:
        raise ValueError("No JSON found in AI response.")
    return json.loads(match.group(0))


def fetch_blogs(interests, level, profession, seen_titles):
    """Call HuggingFace API and return 5 blog recommendations."""
    client = InferenceClient(model=MODEL_ID, token=hugging_api_key)
    prompt = build_prompt(interests, level, profession, seen_titles)
    response = client.chat_completion(
        messages=[{"role": "user", "content": prompt}],
        max_tokens=MAX_TOKENS,
        temperature=TEMPERATURE,
    )
    raw = response.choices[0].message["content"]
    return parse_blogs(raw)


# ─────────────────────────────────────────────
# HTML BUILDER
# ─────────────────────────────────────────────
def build_feed_html(blogs):
    """Turn list of blog dicts into one HTML string for rendering."""
    html_parts = []
    for blog in blogs:
        title     = blog.get("title",     "Untitled")
        btype     = blog.get("type",      "Tutorial")
        platform  = blog.get("platform",  "Medium")
        author    = blog.get("author",    "Unknown")
        read_time = blog.get("read_time", "5 min read")
        summary   = blog.get("summary",   "")
        takeaway  = blog.get("takeaway",  "")
        tags      = blog.get("tags",      [])

        color, bg, stripe_col = TYPE_STYLES.get(btype, TYPE_STYLES["Tutorial"])
        tag_chips = "".join(f'<span class="tag-chip">{t}</span>' for t in tags[:4])
        url = SEARCH_URLS.get(platform, SEARCH_URLS["Medium"]).format(quote(title))

        html_parts.append(f"""
<div class="blog-row">
  <div class="row-stripe" style="background:{stripe_col}"></div>
  <div class="row-content">
    <div class="row-top">
      <span class="type-badge" style="color:{color};background:{bg};border-color:{color}55">{btype}</span>
      <span class="platform-badge">{platform}</span>
      <span class="read-time">⏱ {read_time}</span>
    </div>
    <a class="blog-title-link" href="{url}" target="_blank" rel="noopener">{title}</a>
    <div class="author-line">✍️ {author}</div>
    <div class="blog-summary">{summary}</div>
    <div class="takeaway-box">💡 {takeaway}</div>
    <div class="tags-row">{tag_chips}</div>
  </div>
</div>""")
    return "\n".join(html_parts)


# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────
for k, v in [
    ("blogs", []), ("seen_titles", []), ("last_topics", []),
    ("last_level", "All Levels"), ("last_profession", "Student"),
]:
    if k not in st.session_state:
        st.session_state[k] = v


# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
<div style="padding:20px 0 12px">
  <div style="font-family:'DM Mono',monospace;font-size:9.5px;letter-spacing:.18em;text-transform:uppercase;color:#6A5030;margin-bottom:4px">Your Profile</div>
  <div style="font-family:'Playfair Display',serif;font-size:20px;font-weight:700;color:#D4C4A8">Curate My Feed</div>
</div>""", unsafe_allow_html=True)

    interests  = st.multiselect("Topics", INTEREST_OPTIONS, default=DEFAULT_INTERESTS)
    profession = st.selectbox("Current Profession", PROFESSION_OPTIONS,
                              index=PROFESSION_OPTIONS.index(DEFAULT_PROFESSION))
    level      = st.selectbox("Reading Level", READING_LEVEL_OPTIONS,
                              index=DEFAULT_LEVEL_INDEX)
    st.markdown("")
    generate   = st.button("✦  Start My Blog Feed")

    


# ─────────────────────────────────────────────
# MASTHEAD
# ─────────────────────────────────────────────
st.markdown("""
<div class="masthead">
  <div class="mh-row">
    <div class="logo">BlogAI</div>
    <div class="logo-pill">✦ AI Curated</div>
  </div>
  <div class="tagline">Intelligent reading recommendations — tailored to your curiosity, every time.</div>
</div>
<div class="divider"></div>""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# GENERATE
# ─────────────────────────────────────────────
if generate:
    if not interests:
        st.error("⚠️ Please select at least one topic.")
    else:
        st.session_state.blogs            = []
        st.session_state.seen_titles      = []
        st.session_state.last_topics      = interests
        st.session_state.last_level       = level
        st.session_state.last_profession  = profession

        with st.spinner("📚 Finding your first 5 blogs..."):
            try:
                blogs = fetch_blogs(interests, level, profession, [])
                st.session_state.blogs       = blogs
                st.session_state.seen_titles = [b.get("title", "") for b in blogs]
            except Exception as e:
                st.error(f"❌ {e}")


# ─────────────────────────────────────────────
# FEED
# ─────────────────────────────────────────────
if st.session_state.blogs:
    st.markdown(build_feed_html(st.session_state.blogs), unsafe_allow_html=True)

    st.markdown(
        '<div class="load-more-wrap"><div class="load-hint">SCROLL FOR MORE · CLICK ANY TITLE TO READ</div></div>',
        unsafe_allow_html=True,
    )

    if st.button("📖  Load More"):
        with st.spinner("✨ Fetching  more blogs..."):
            try:
                new_blogs = fetch_blogs(
                    st.session_state.last_topics,
                    st.session_state.last_level,
                    st.session_state.last_profession,
                    st.session_state.seen_titles,
                )
                st.session_state.blogs       += new_blogs
                st.session_state.seen_titles += [b.get("title", "") for b in new_blogs]
                st.rerun()
            except Exception as e:
                st.error(f"❌ {e}")
else:
    st.markdown("""
<div class="empty-wrap">
  <div class="empty-icon">📖</div>
  <div class="empty-title">Your reading list awaits</div>
  <div class="empty-sub">
    Pick your topics &amp; profession in the sidebar,<br>
    then hit <strong>Start My Blog Feed</strong>.<br>
    Click any blog title to open it — load more anytime.
  </div>
</div>""", unsafe_allow_html=True)

