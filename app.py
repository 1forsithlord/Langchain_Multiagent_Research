import html

import streamlit as st

from src.pipelines.pipeline import run_research_pipeline


# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Research AI Studio",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600&family=Inter:wght@400;500;600&display=swap');

:root {
    --black: #0A0A0A;
    --panel: #141311;
    --line: #2A2722;
    --cream: #F1E9D8;
    --muted: #9C9483;
    --accent: #C9A96A;
}

.stApp { background: var(--black); color: var(--cream); font-family: 'Inter', sans-serif; }
header[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 1080px; padding-top: 3.5rem; }

h1, h2, h3, h4 { font-family: 'Fraunces', serif !important; font-weight: 500 !important; color: var(--cream) !important; }

section[data-testid="stSidebar"] { background: var(--panel); border-right: 1px solid var(--line); }

/* Hero */
.eyebrow { color: var(--accent); font-size: 12px; letter-spacing: .24em; text-transform: uppercase; }
.main-title { font-family: 'Fraunces', serif; font-size: 52px; line-height: 1.1; color: var(--cream); margin: 8px 0; }
.subtitle { color: var(--muted); font-size: 16px; margin-bottom: 28px; }

/* Agent cards */
.agents { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 12px; margin-top: 16px; }
.agent-card { background: var(--panel); border: 1px solid var(--line); border-radius: 14px; padding: 18px; transition: border-color .2s, transform .2s; }
.agent-card:hover { border-color: var(--accent); transform: translateY(-2px); }
.agent-num { font-family: 'Fraunces', serif; color: var(--accent); font-size: 13px; }
.agent-name { color: var(--cream); font-weight: 600; margin: 8px 0 4px; }
.agent-desc { color: var(--muted); font-size: 13px; line-height: 1.5; }

/* Sidebar rows */
.side-row { display: flex; justify-content: space-between; padding: 9px 0; border-bottom: 1px solid var(--line); font-size: 13px; }
.side-row span:first-child { color: var(--muted); }

/* Form */
div[data-testid="stForm"] { background: var(--panel); border: 1px solid var(--line); border-radius: 16px; padding: 22px; }
div[data-testid="stTextArea"] textarea { background: var(--black); color: var(--cream); }
div[data-testid="stTextArea"] textarea::placeholder { color: #6F685B; }

/* Buttons */
.stButton button, .stDownloadButton button, .stFormSubmitButton button {
    border-radius: 999px; border: 1px solid var(--line); background: transparent; color: var(--cream); transition: all .2s;
}
.stButton button:hover, .stDownloadButton button:hover { border-color: var(--accent); color: var(--accent); }
.stFormSubmitButton button { background: var(--cream); border-color: var(--cream); color: var(--black); font-weight: 600; }
.stFormSubmitButton button p { color: var(--black); }
.stFormSubmitButton button:hover { background: var(--accent); border-color: var(--accent); color: var(--black); }

/* Tabs */
button[data-baseweb="tab"] { color: var(--muted); }
button[data-baseweb="tab"][aria-selected="true"] { color: var(--cream); }
div[data-baseweb="tab-highlight"] { background: var(--accent); }

hr { border-color: var(--line) !important; }
</style>
""", unsafe_allow_html=True)


AGENTS = [
    ("01", "Search Agent", "Finds relevant sources on the web."),
    ("02", "Reader Agent", "Extracts the content that matters."),
    ("03", "Writer Agent", "Drafts a structured research report."),
    ("04", "Critic Agent", "Reviews the report and flags gaps."),
]


# ==========================================
# SESSION STATE
# ==========================================

if "pipeline_results" not in st.session_state:
    st.session_state.pipeline_results = None

if "last_topic" not in st.session_state:
    st.session_state.last_topic = ""


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("## Research AI")
    st.caption("Multi-Agent Research Studio")
    st.divider()

    st.markdown(
        '<div class="side-row"><span>Model</span><span>Qwen3:8B</span></div>'
        '<div class="side-row"><span>Inference</span><span>Ollama (local)</span></div>'
        '<div class="side-row"><span>Framework</span><span>LangChain</span></div>',
        unsafe_allow_html=True,
    )

    st.write("")

    if st.button("Clear workspace", use_container_width=True):
        st.session_state.pipeline_results = None
        st.session_state.last_topic = ""
        st.rerun()

    st.caption("Research AI Studio v1.0")


# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<div class="eyebrow">Multi-agent workspace</div>'
    '<div class="main-title">Research Intelligence</div>'
    '<div class="subtitle">Ask one question. Four agents search, read, write and critique.</div>',
    unsafe_allow_html=True,
)


# ==========================================
# TOPIC INPUT
# ==========================================

with st.form("research_form"):

    topic = st.text_area(
        "What would you like to research?",
        placeholder="Example: The impact of Retrieval Augmented Generation on Large Language Models...",
        height=110,
    )

    submitted = st.form_submit_button("Start research  →", use_container_width=True)


# ==========================================
# EXECUTE PIPELINE
# ==========================================

if submitted:

    if not topic.strip():
        st.warning("Please enter a research topic.")

    else:
        st.session_state.pipeline_results = None
        st.session_state.last_topic = topic

        try:
            with st.spinner("Agents are working: search, read, write, critique..."):
                st.session_state.pipeline_results = run_research_pipeline(topic)

            st.toast("Research complete", icon="✅")

        except Exception as error:
            st.error("Research pipeline failed.")
            st.exception(error)


# ==========================================
# RESULTS / EMPTY STATE
# ==========================================

results = st.session_state.pipeline_results

if results:

    st.divider()
    st.markdown("## Research results")
    st.markdown(
        f'<div class="subtitle">{html.escape(st.session_state.last_topic)}</div>',
        unsafe_allow_html=True,
    )

    tab1, tab2, tab3, tab4 = st.tabs(
        ["Final report", "Critic review", "Search results", "Scraped content"]
    )

    with tab1:
        st.markdown(results["report"])
        st.download_button(
            "Download report",
            data=results["report"],
            file_name="research_report.md",
            mime="text/markdown",
        )

    with tab2:
        st.markdown(results["critique"])
        st.download_button(
            "Download review",
            data=results["critique"],
            file_name="critic_review.md",
            mime="text/markdown",
        )

    with tab3:
        st.markdown(results["search_results"])

    with tab4:
        st.markdown(results["scraped_content"])

else:

    cards = "".join(
        f'<div class="agent-card"><div class="agent-num">{num}</div>'
        f'<div class="agent-name">{name}</div>'
        f'<div class="agent-desc">{desc}</div></div>'
        for num, name, desc in AGENTS
    )
    st.markdown(f'<div class="agents">{cards}</div>', unsafe_allow_html=True)
