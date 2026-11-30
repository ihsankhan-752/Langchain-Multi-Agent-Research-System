import streamlit as st
from src.pipelines.pipeline import run_research_pipeline

# --- Page Config ---
st.set_page_config(
    page_title="BriefForge — AI Research Briefs",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- Minimal Dark Product Styling ---
st.markdown(
    """
    <style>
        /* Hide Streamlit default menu, footer, and top-right Share/GitHub toolbar */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        [data-testid="stToolbar"] {display: none !important;}
        [data-testid="stDecoration"] {display: none !important;}
        [data-testid="stStatusWidget"] {display: none !important;}
        header[data-testid="stHeader"] {
            background: transparent !important;
        }

        .stApp {
            background-color: #090D16;
            color: #F3F4F6;
        }
        [data-testid="stSidebar"] {
            background-color: #0E131F;
            border-right: 1px solid #1E2638;
        }
        .main .block-container {
            max-width: 900px;
            padding-top: 2rem;
            padding-bottom: 4rem;
        }
        .brand-pill {
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            background: rgba(99, 102, 241, 0.14);
            border: 1px solid rgba(99, 102, 241, 0.35);
            color: #A5B4FC;
            font-size: 0.78rem;
            font-weight: 600;
            letter-spacing: 0.04em;
            padding: 0.28rem 0.8rem;
            border-radius: 999px;
            margin-bottom: 0.85rem;
        }
        .hero-heading {
            font-size: 2.15rem;
            font-weight: 700;
            letter-spacing: -0.02em;
            color: #FFFFFF;
            line-height: 1.2;
            margin: 0 0 0.45rem 0;
        }
        .hero-subtitle {
            font-size: 1rem;
            color: #9CA3AF;
            margin: 0 0 1.6rem 0;
        }
        .feature-row {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 0.85rem;
            margin-bottom: 1.75rem;
        }
        .feature-card {
            background-color: #111827;
            border: 1px solid #1F2937;
            border-radius: 12px;
            padding: 1rem 1.1rem;
        }
        .feature-title {
            font-size: 0.9rem;
            font-weight: 600;
            color: #F9FAFB;
            margin-bottom: 0.25rem;
        }
        .feature-desc {
            font-size: 0.8rem;
            color: #9CA3AF;
            margin: 0;
        }
        .brief-card {
            background-color: #111827;
            border: 1px solid #1F2937;
            border-radius: 14px;
            padding: 2rem 2.25rem;
            margin-top: 0.75rem;
            line-height: 1.7;
        }
        .brief-card h1, .brief-card h2, .brief-card h3 {
            color: #F9FAFB;
            margin-top: 1.25rem;
        }
        .brief-card a {
            color: #818CF8;
            text-decoration: none;
        }
        .brief-card a:hover {
            text-decoration: underline;
        }
        .stTextInput > div > div > input {
            background-color: #111827;
            border: 1px solid #283142;
            color: #F9FAFB;
            border-radius: 10px;
            padding: 0.75rem 1rem;
            font-size: 0.98rem;
        }
        .stTextInput > div > div > input:focus {
            border-color: #6366F1;
            box-shadow: 0 0 0 1px #6366F1;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def extract_text(content) -> str:
    """Normalize LLM response content to clean text."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(
            block["text"] if isinstance(block, dict) and "text" in block else str(block)
            for block in content
        )
    return str(content)


# --- Session State ---
if "result" not in st.session_state:
    st.session_state.result = None
if "active_topic" not in st.session_state:
    st.session_state.active_topic = ""
if "query_box" not in st.session_state:
    st.session_state.query_box = ""
if "history" not in st.session_state:
    st.session_state.history = []


def set_topic(text: str):
    st.session_state.query_box = text


def load_from_history(item: dict):
    st.session_state.active_topic = item["topic"]
    st.session_state.query_box = item["topic"]
    st.session_state.result = {
        "report": item["report"],
        "feedback": item["feedback"],
    }


# --- Sidebar ---
with st.sidebar:
    st.markdown("## ✦ BriefForge")
    st.caption("Autonomous Web Intelligence & Executive Briefs")

    st.divider()
    st.markdown("#### ✨ Capabilities")
    st.markdown(
        """
        - 🌐 **Live Web Discovery** — Scans up-to-date articles & reports
        - 📑 **Deep Source Reading** — Extracts full-page context, not snippets
        - 🧭 **Structured Synthesis** — Delivers cited, executive-ready briefs
        - 🛡️ **Quality Verification** — Built-in editorial accuracy review
        """
    )

    st.divider()
    st.markdown("#### 💡 Explore Topics")
    presets = [
        ("🤖", "Enterprise AI Agents in 2026", "Key trends in AI agents in enterprise production in 2026"),
        ("📱", "Flutter vs React Native 2026", "Flutter vs React Native ecosystem and performance in 2026"),
        ("⚡", "Global AI Chip Outlook", "Global AI chip and semiconductor supply chain outlook 2026"),
        ("🌍", "Clean Energy Breakthroughs", "Major renewable energy and battery storage breakthroughs in 2026"),
    ]
    for icon, label, full_query in presets:
        st.button(
            f"{icon}  {label}",
            on_click=set_topic,
            args=(full_query,),
            use_container_width=True,
        )

    if st.session_state.history:
        st.divider()
        st.markdown("#### 🕘 Recent Briefs")
        for idx, item in enumerate(reversed(st.session_state.history[-5:])):
            st.button(
                f"📄 {item['topic'][:32]}...",
                key=f"hist_{idx}",
                on_click=load_from_history,
                args=(item,),
                use_container_width=True,
            )

    st.divider()
    if st.button("🗑️  Reset Workspace", use_container_width=True):
        st.session_state.result = None
        st.session_state.active_topic = ""
        st.session_state.query_box = ""
        st.rerun()

# --- Main Workspace ---
st.markdown('<div class="brand-pill">✦ LIVE WEB INTELLIGENCE</div>', unsafe_allow_html=True)
st.markdown('<h1 class="hero-heading">Deep Research, Synthesized in Seconds.</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="hero-subtitle">Ask any question or enter a market topic to generate a structured, source-cited research brief.</p>',
    unsafe_allow_html=True,
)

# Value Cards (shown when no report is active yet)
if not st.session_state.result:
    st.markdown(
        """
        <div class="feature-row">
            <div class="feature-card">
                <div class="feature-title">🔍 Real-Time Sources</div>
                <p class="feature-desc">Searches live web publications instead of relying on stale training data.</p>
            </div>
            <div class="feature-card">
                <div class="feature-title">📖 Full-Article Extraction</div>
                <p class="feature-desc">Reads full page content to pull verified facts, numbers, and citations.</p>
            </div>
            <div class="feature-card">
                <div class="feature-title">📊 Executive Formatting</div>
                <p class="feature-desc">Organizes findings into clear takeaways with exportable Markdown.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# --- Search Input Bar ---
col_input, col_btn = st.columns([4.4, 1.2])
with col_input:
    topic = st.text_input(
        "Research query",
        key="query_box",
        placeholder="🔍  Enter a topic, market trend, or technical question...",
        label_visibility="collapsed",
    )
with col_btn:
    generate_btn = st.button("🚀 Generate", type="primary", use_container_width=True)

# --- Execute Research ---
if generate_btn:
    if not topic.strip():
        st.warning("⚠️ Please enter a topic above before generating a brief.")
    else:
        with st.spinner("🌐 Gathering live sources and synthesizing your research brief..."):
            raw_state = run_research_pipeline(topic.strip())
            report_text = extract_text(raw_state.get("report", ""))
            feedback_text = extract_text(raw_state.get("feedback", ""))

            st.session_state.result = {
                "report": report_text,
                "feedback": feedback_text,
            }
            st.session_state.active_topic = topic.strip()
            st.session_state.history.append({
                "topic": topic.strip(),
                "report": report_text,
                "feedback": feedback_text,
            })
            st.rerun()

# --- Render Generated Brief ---
if st.session_state.result:
    st.divider()

    header_col, action_col1, action_col2 = st.columns([3.4, 1.4, 0.9])
    with header_col:
        st.subheader(f"📑 {st.session_state.active_topic}")
    with action_col1:
        st.download_button(
            label="📥 Export .md",
            data=f"# {st.session_state.active_topic}\n\n{st.session_state.result['report']}",
            file_name="research_brief.md",
            mime="text/markdown",
            use_container_width=True,
        )
    with action_col2:
        if st.button("✨ New", use_container_width=True):
            st.session_state.result = None
            st.session_state.active_topic = ""
            st.session_state.query_box = ""
            st.rerun()

    st.markdown(
        f'<div class="brief-card">\n\n{st.session_state.result["report"]}\n\n</div>',
        unsafe_allow_html=True,
    )

    if st.session_state.result.get("feedback"):
        st.write("")
        with st.expander("🛡️ Editorial Quality Review"):
            st.markdown(st.session_state.result["feedback"])