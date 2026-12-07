import streamlit as st

st.set_page_config(page_title="AI Interview Coach", layout="wide", initial_sidebar_state="expanded")

# ----------------------------------------------------------------------------
# Sample data (replace with real data / DB calls)
# ----------------------------------------------------------------------------
USER_NAME = "[Your name]"
TARGET_ROLE = "[YOUR TARGET ROLE]"

STATS = [
    {"label": "ATS score", "value": "82/100", "pct": 82, "sub": "Resume analysis"},
    {"label": "Job match", "value": "87%", "pct": 87, "sub": "vs target job description"},
    {"label": "Interview score", "value": "8.3/10", "pct": 83, "sub": "Latest mock interview"},
    {"label": "Skill gaps", "value": "3", "pct": 20, "sub": "Docker, CI/CD, REST APIs"},
]

SESSION_SCORES = {"S1": 5.4, "S2": 6.2, "S3": 6.9, "S4": 7.5, "S5": 7.9, "S6": 8.3}

ROADMAP = [("SQL fundamentals", 60), ("Docker basics", 20), ("System design", 35)]

FEEDBACK_TEXT = (
    "Strong situation and task. Add a clearer action and a measurable "
    "result to complete the STAR structure."
)
FEEDBACK_TAGS = ["Pace 132 wpm", "3 filler words"]

MENU = ["Dashboard", "Resume", "Interview", "My Sessions", "Reports"]
BOTTOM_MENU = ["Settings", "Help", "Log out"]

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"

# ----------------------------------------------------------------------------
# Styling
# ----------------------------------------------------------------------------
GREEN = "#14463B"
ORANGE = "#F26B3A"
YELLOW = "#F5CB5C"
BEIGE = "#EDE5D5"
PURPLE = "#E5A8F2"
INK = "#14201C"
MUTED = "#6B6F76"

st.markdown(
    f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&display=swap');

html, body, [class*="css"], .stApp {{ font-family: 'Outfit', sans-serif; color: {INK}; }}
.stApp {{ background: #E4E9F7; }}
header[data-testid="stHeader"] {{ display: none; }}
#MainMenu, footer {{ visibility: hidden; }}

/* main panel */
.block-container {{
    background: linear-gradient(180deg, #D8DFF7 0%, #E4E9F9 100%);
    border-radius: 28px;
    padding: 2rem 2.2rem 2.2rem 2.2rem !important;
    margin-top: 1.2rem;
    max-width: 100%;
}}

/* sidebar */
section[data-testid="stSidebar"] {{ background: #E4E9F7; width: 280px !important; }}
section[data-testid="stSidebar"] > div:first-child {{
    background: #fff; border-radius: 28px; margin: 1.2rem 0 1.2rem 1rem; padding: 0.6rem 0.6rem;
}}
.brand {{ font-weight: 700; letter-spacing: .5px; font-size: 1.15rem; margin: .8rem 0 1.4rem .3rem; }}
.menu-label {{ font-size: .85rem; color: {MUTED}; margin: 0 0 .6rem .3rem; letter-spacing: .5px; }}

/* sidebar nav buttons look like menu rows */
section[data-testid="stSidebar"] .stButton > button {{
    width: 100%; justify-content: flex-start; background: transparent; border: none;
    color: {INK}; font-weight: 600; font-size: 1rem; padding: .45rem .4rem; box-shadow: none;
}}
section[data-testid="stSidebar"] .stButton > button:hover {{ background: #F4F1EA; color: {INK}; }}
section[data-testid="stSidebar"] .stButton > button p {{ font-weight: 600; }}

.dot {{ display:inline-block; width:30px; height:30px; border-radius:10px; background:{BEIGE};
        vertical-align:middle; margin-right:14px; }}
.dot.active {{ background:{ORANGE}; }}
.nav-row {{ display:flex; align-items:center; padding:.45rem .4rem; font-weight:600; }}

.voice-chip {{
    width: 90px; height: 90px; border-radius: 22px; background: {PURPLE};
    display:flex; align-items:center; justify-content:center; font-weight:700; font-size:.95rem;
    margin: 1.2rem 0 .4rem .3rem;
}}

/* headings */
.page-title {{ font-size: 2.3rem; font-weight: 700; margin: 0; line-height: 1.1; }}
.page-sub {{ color: {MUTED}; font-size: .95rem; margin-top: .25rem; }}

/* user chip */
.user-chip {{ display:flex; align-items:center; gap:.7rem; justify-content:flex-end; height:100%; font-weight:500; }}
.avatar {{ width:38px; height:38px; border-radius:50%; background:{YELLOW};
           display:flex; align-items:center; justify-content:center; font-weight:700; }}

/* generic white card */
.card {{ background:#fff; border-radius:22px; padding:1.3rem 1.5rem; height:100%; }}
.card h3 {{ font-size:1.35rem; font-weight:700; margin:0 0 .8rem 0; }}
.stat-label {{ color:{MUTED}; font-size:.95rem; }}
.stat-value {{ font-size:2.6rem; font-weight:700; line-height:1.15; margin:.2rem 0 .6rem 0; }}
.stat-sub {{ color:{MUTED}; font-size:.9rem; margin-top:.6rem; }}
.bar-track {{ background:#E7E3DA; height:7px; border-radius:99px; overflow:hidden; }}
.bar-fill {{ background:{GREEN}; height:100%; border-radius:99px; }}

/* bar chart */
.chart {{ display:flex; align-items:flex-end; justify-content:space-around; height:230px; padding-top:10px; }}
.chart .col {{ display:flex; flex-direction:column; align-items:center; width:70px; }}
.chart .bar {{ width:56px; background:{GREEN}; border-radius:10px 10px 0 0; }}
.chart .lbl {{ margin-top:.5rem; color:{MUTED}; font-size:.9rem; }}

/* roadmap */
.rm-row {{ margin-bottom:1rem; }}
.rm-head {{ display:flex; justify-content:space-between; font-size:1rem; margin-bottom:.35rem; }}
.rm-head span:last-child {{ color:{MUTED}; font-size:.9rem; }}

/* feedback */
.fb-text {{ color:{MUTED}; font-size:1rem; line-height:1.6; }}
.tag {{ display:inline-block; background:#F8EFD6; padding:.3rem .8rem; border-radius:99px;
        font-size:.85rem; margin:.9rem .5rem 0 0; }}

/* keyed containers */
.st-key-next_action {{ background:{GREEN}; border-radius:26px; padding:1.5rem 1.6rem; color:#fff; min-height:338px; }}
.st-key-next_action h3 {{ color:#fff; font-size:1.35rem; font-weight:700; margin:0 0 .8rem 0; }}
.st-key-next_action p {{ color:#fff; font-size:1.05rem; line-height:1.7; }}

/* primary action buttons */
.st-key-start_voice button {{
    background:{GREEN}; color:#fff; border:none; border-radius:16px; font-weight:600;
    padding:.9rem 1.4rem; font-size:1.05rem;
}}
.st-key-start_voice button:hover {{ background:#0E3329; color:#fff; }}
.st-key-practise button {{
    background:{YELLOW}; color:{INK}; border:none; border-radius:14px; font-weight:600;
    padding:.8rem 1.5rem; font-size:1.05rem;
}}
.st-key-practise button:hover {{ background:#F0BF40; color:{INK}; }}
</style>
""",
    unsafe_allow_html=True,
)


# ----------------------------------------------------------------------------
# Sidebar
# ----------------------------------------------------------------------------
with st.sidebar:
    st.markdown('<div class="brand">AI INTERVIEW COACH</div>', unsafe_allow_html=True)
    st.markdown('<div class="menu-label">MENU</div>', unsafe_allow_html=True)

    for item in MENU:
        active = "active" if st.session_state.page == item else ""
        c1, c2 = st.columns([1, 5], vertical_alignment="center")
        c1.markdown(f'<span class="dot {active}"></span>', unsafe_allow_html=True)
        if c2.button(item, key=f"nav_{item}"):
            st.session_state.page = item
            st.rerun()

    st.markdown("<div style='height:240px'></div>", unsafe_allow_html=True)

    for item in BOTTOM_MENU:
        c1, c2 = st.columns([1, 5], vertical_alignment="center")
        c1.markdown('<span class="dot"></span>', unsafe_allow_html=True)
        c2.button(item, key=f"nav_{item}")

    st.markdown('<div class="voice-chip">VOICE</div>', unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# Main content
# ----------------------------------------------------------------------------
if st.session_state.page != "Dashboard":
    st.markdown(f'<div class="page-title">{st.session_state.page}</div>', unsafe_allow_html=True)
    st.info("This page is a placeholder. Build it out here.")
    st.stop()

# Header
h1, h2, h3 = st.columns([6, 2.2, 1.6], vertical_alignment="center")
with h1:
    st.markdown(
        f"""
        <div class="page-title">Dashboard</div>
        <div class="page-sub">Welcome back · Target role: {TARGET_ROLE} · Sample data</div>
        """,
        unsafe_allow_html=True,
    )
with h2:
    if st.button("Start voice interview", key="start_voice", use_container_width=True):
        st.toast("Starting voice interview…")
with h3:
    st.markdown(
        f'<div class="user-chip"><div class="avatar">{USER_NAME.strip("[]")[:1].upper() or "Y"}</div>'
        f"<span>{USER_NAME}</span></div>",
        unsafe_allow_html=True,
    )

st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)

# Stat cards
cols = st.columns(4)
for col, s in zip(cols, STATS):
    with col:
        st.markdown(
            f"""
            <div class="card">
              <div class="stat-label">{s['label']}</div>
              <div class="stat-value">{s['value']}</div>
              <div class="bar-track"><div class="bar-fill" style="width:{s['pct']}%"></div></div>
              <div class="stat-sub">{s['sub']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

# Chart + Next best action
left, right = st.columns([2, 1])
with left:
    bars = "".join(
        f'<div class="col"><div class="bar" style="height:{score / 10 * 100 * 2.1:.0f}px"></div>'
        f'<div class="lbl">{name}</div></div>'
        for name, score in SESSION_SCORES.items()
    )
    st.markdown(
        f"""
        <div class="card">
          <h3>Interview score by session</h3>
          <div class="chart">{bars}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with right:
    with st.container(key="next_action"):
        st.markdown(
            """
            <h3>Next best action</h3>
            <p>Your Projects section is the weakest part of your resume.
            Practise a behavioural round, then add measurable results.</p>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Practise now", key="practise"):
            st.toast("Launching behavioural round…")

st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

# Roadmap + Feedback
b1, b2 = st.columns(2)
with b1:
    rows = "".join(
        f"""
        <div class="rm-row">
          <div class="rm-head"><span>{name}</span><span>{pct}%</span></div>
          <div class="bar-track"><div class="bar-fill" style="width:{pct}%"></div></div>
        </div>
        """
        for name, pct in ROADMAP
    )
    st.markdown(f'<div class="card"><h3>Learning roadmap</h3>{rows}</div>', unsafe_allow_html=True)
with b2:
    tags = "".join(f'<span class="tag">{t}</span>' for t in FEEDBACK_TAGS)
    st.markdown(
        f"""
        <div class="card">
          <h3>Recent feedback</h3>
          <div class="fb-text">{FEEDBACK_TEXT}</div>
          {tags}
        </div>
        """,
        unsafe_allow_html=True,
    )
