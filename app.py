import streamlit as st
import openai
import time

st.set_page_config(
    page_title="Vezpr — JD Generator",
    page_icon="🔷",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── CSS — Vezpr brand (clean, professional, blue/white) ──────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

.stApp {
    background: #f4f6fb;
    color: #1a1d2e;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0f1629 !important;
    border-right: none !important;
}
[data-testid="stSidebar"] * { color: #c8d0e8 !important; }
[data-testid="stSidebar"] .stSelectbox > div > div > div,
[data-testid="stSidebar"] .stTextInput > div > div > input {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    color: #e8ecf8 !important;
}

/* Top nav bar */
.vezpr-nav {
    background: #ffffff;
    border-bottom: 1px solid #e8ecf4;
    padding: 14px 32px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 32px;
    border-radius: 0 0 12px 12px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05);
}
.vezpr-logo {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 20px;
    font-weight: 800;
    color: #0f1629;
    letter-spacing: -0.5px;
}
.vezpr-logo span { color: #2563eb; }
.nav-badge {
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    color: #1d4ed8;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
    padding: 4px 12px;
    border-radius: 20px;
}

/* Page title */
.page-title {
    margin-bottom: 32px;
}
.page-title h2 {
    font-size: 26px;
    font-weight: 700;
    color: #0f1629;
    margin: 0 0 6px;
}
.page-title p {
    font-size: 14px;
    color: #6b7a99;
    margin: 0;
}

/* Progress stepper */
.stepper {
    display: flex;
    align-items: center;
    gap: 0;
    margin-bottom: 32px;
    background: white;
    border: 1px solid #e8ecf4;
    border-radius: 12px;
    padding: 16px 24px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
}
.step {
    display: flex;
    align-items: center;
    gap: 10px;
    flex: 1;
}
.step-circle {
    width: 28px;
    height: 28px;
    border-radius: 50%;
    background: #e8ecf4;
    color: #6b7a99;
    font-size: 12px;
    font-weight: 700;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}
.step-circle.active {
    background: #2563eb;
    color: white;
}
.step-circle.done {
    background: #10b981;
    color: white;
}
.step-text {
    font-size: 13px;
    color: #6b7a99;
}
.step-text.active { color: #0f1629; font-weight: 600; }
.step-line {
    height: 1px;
    width: 40px;
    background: #e8ecf4;
    flex-shrink: 0;
    margin: 0 8px;
}

/* White card sections */
.form-section {
    background: white;
    border: 1px solid #e8ecf4;
    border-radius: 14px;
    padding: 24px;
    margin-bottom: 16px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
}
.form-section-title {
    font-size: 13px;
    font-weight: 700;
    color: #0f1629;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 16px;
    display: flex;
    align-items: center;
    gap: 8px;
}
.form-section-title .icon {
    background: #eff6ff;
    color: #2563eb;
    width: 24px;
    height: 24px;
    border-radius: 6px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 13px;
}

/* Input styling */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stSelectbox > div > div > div {
    background: #f8faff !important;
    border: 1.5px solid #e2e8f0 !important;
    border-radius: 8px !important;
    color: #1a1d2e !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 14px !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #2563eb !important;
    box-shadow: 0 0 0 3px rgba(37,99,235,0.08) !important;
    background: white !important;
}
label {
    color: #374151 !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

/* Buttons */
.stButton > button {
    background: #2563eb !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-weight: 700 !important;
    font-size: 14px !important;
    padding: 12px 28px !important;
    width: 100% !important;
    letter-spacing: 0.2px !important;
    transition: all 0.15s !important;
}
.stButton > button:hover {
    background: #1d4ed8 !important;
}

/* Output */
.output-card {
    background: white;
    border: 1px solid #e8ecf4;
    border-radius: 14px;
    padding: 28px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
}
.output-toolbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 20px;
    padding-bottom: 16px;
    border-bottom: 1px solid #f1f5f9;
}
.output-title {
    font-size: 16px;
    font-weight: 700;
    color: #0f1629;
}
.badge-reviewed {
    background: #dcfce7;
    border: 1px solid #bbf7d0;
    color: #15803d;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
    padding: 4px 10px;
    border-radius: 20px;
}
.badge-draft {
    background: #fef9c3;
    border: 1px solid #fde68a;
    color: #92400e;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
    padding: 4px 10px;
    border-radius: 20px;
}
.jd-text {
    font-size: 14px;
    line-height: 1.85;
    color: #334155;
    white-space: pre-wrap;
}

/* Info bar */
.info-bar {
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    border-radius: 10px;
    padding: 12px 16px;
    font-size: 13px;
    color: #1d4ed8;
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    gap: 10px;
}

/* Platform export tags */
.export-tags {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    margin-top: 16px;
    padding-top: 16px;
    border-top: 1px solid #f1f5f9;
}
.export-tag {
    background: #f8faff;
    border: 1px solid #e2e8f0;
    border-radius: 6px;
    padding: 5px 12px;
    font-size: 12px;
    color: #6b7a99;
    font-weight: 500;
}

/* Empty state */
.empty-state {
    text-align: center;
    padding: 80px 32px;
    color: #c8d0e0;
}
.empty-icon {
    font-size: 40px;
    margin-bottom: 16px;
    opacity: 0.4;
}
.empty-title {
    font-size: 16px;
    font-weight: 600;
    color: #9aa5bf;
    margin-bottom: 8px;
}
.empty-sub {
    font-size: 13px;
    color: #c8d0e0;
}

/* Hide streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 0 !important; max-width: 1200px; }

/* Divider */
.section-divider {
    border: none;
    border-top: 1px solid #f1f5f9;
    margin: 20px 0;
}

/* Warning */
.warn-bar {
    background: #fef2f2;
    border: 1px solid #fecaca;
    border-radius: 8px;
    padding: 10px 14px;
    font-size: 13px;
    color: #dc2626;
    margin-bottom: 12px;
}

/* Generating animation */
.gen-status {
    display: flex;
    align-items: center;
    gap: 12px;
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    border-radius: 10px;
    padding: 16px 20px;
    font-size: 14px;
    color: #1d4ed8;
    font-weight: 500;
    margin-bottom: 16px;
}
.spinner {
    width: 16px;
    height: 16px;
    border: 2.5px solid #bfdbfe;
    border-top: 2.5px solid #2563eb;
    border-radius: 50%;
    animation: spin 0.8s linear infinite;
    flex-shrink: 0;
}
@keyframes spin { to { transform: rotate(360deg); } }
</style>
""", unsafe_allow_html=True)

# ─── Prompts (same logic, Vezpr tone) ─────────────────────────────────────────
ROLE_EXTRA = {
    "Technical (Engineer / DevOps / SRE)": "\nFor technical roles: State system scale, describe current architecture briefly, name the main technical problem, specify autonomy level.",
    "Product (PM / Designer / Analyst)": "\nFor product roles: Describe product and users, state key metrics this role affects, describe decision-making process.",
    "Leadership (Team Lead / Head of / VP / CTO)": "\nFor leadership roles: Describe company stage and team size, outline 6 and 12-month expectations, name 2-3 strategic priorities.",
    "Sales / Customer Success / Marketing": "\nFor non-technical roles: Focus on 90-day measurable outcomes. Extra forbidden: 'results-oriented', 'self-starter', 'passionate', 'go-getter'.",
    "Operations / Finance / Legal / HR": "\nFor ops/support roles: Focus on process ownership, systems used, and decision authority. Avoid 'detail-oriented', 'organized', 'team player'.",
}

GENERATION_SYSTEM = """You are a senior talent acquisition specialist at Vezpr, an AI-powered hiring platform.

Write a job description that acts as a filter — attracting the right candidates and making unqualified ones self-select out.

STRICT RULES:
- Open with 2-3 sentences about the ACTUAL WORK, not the company
- Required skills: max 5 only
- Nice to have: max 5 only
- First 90 days: 3-5 SPECIFIC, concrete tasks (not vague verbs)
- Include team size, work format, stack
- Include Anti-requirements section (who should NOT apply)
- If salary not provided, write [ADD SALARY RANGE]
- NEVER use: fast-growing, market leader, proactive, multitasking, passionate, rockstar, ninja, dynamic, innovative, cutting-edge, synergy, competitive salary, unique opportunity, fast-paced, world-class
- Tone: precise, direct, respectful — zero corporate hype
- Length: 420-550 words"""

REVIEW_SYSTEM = """You are a senior hiring consultant at Vezpr doing a quality review pass.

Check the JD against: specificity (month-1 clarity), filtering effectiveness, cliché removal, requirements realism, and transparency (no hidden conditions).

Mark every improvement with [CHANGED] inline. Return only the revised JD."""


def call_openai(system: str, user: str, api_key: str, model: str) -> str:
    client = openai.OpenAI(api_key=api_key)
    resp = client.chat.completions.create(
        model=model,
        messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
        temperature=0.7,
        max_tokens=1500,
    )
    return resp.choices[0].message.content


def build_context(d: dict) -> str:
    return f"""
Role: {d['role_title']} | Type: {d['role_type']} | Company: {d.get('company', 'Not specified')}
Department: {d.get('department', 'Not specified')} | Reports to: {d.get('reports_to', 'Not specified')}

Why this role opened: {d['reason']}
First 90-day tasks: {d['tasks']}
Production stack / toolset: {d.get('stack', 'Not specified')}
Team context: {d.get('team', 'Not specified')}
Required skills: {d['must_have']}
Nice to have: {d.get('nice_to_have', 'None')}
Work format & conditions: {d.get('conditions', 'Not specified')}
Salary range: {d.get('salary', 'Not specified')}
Location / timezone: {d.get('location', 'Not specified')}
Anti-requirements (who NOT to hire): {d.get('anti_req', 'Not specified')}
Past hiring mistakes to avoid: {d.get('anti_patterns', 'None')}
Platform to post on: {d.get('platform', 'General')}
"""


# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding:20px 0 16px;text-align:center;border-bottom:1px solid rgba(255,255,255,0.08);margin-bottom:20px;">
        <div style="font-size:22px;font-weight:800;color:white;letter-spacing:-0.5px;">
            vez<span style="color:#3b82f6">pr</span>
        </div>
        <div style="font-size:11px;color:#4a5580;letter-spacing:1px;text-transform:uppercase;margin-top:4px;">
            JD Generator
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("**API Configuration**")
    api_key = st.text_input("OpenAI API Key", type="password", placeholder="sk-...")
    model = st.selectbox("Model", ["gpt-4o-mini", "gpt-4o"], index=0)

    st.markdown("---")
    st.markdown("**Cost per generation**")
    cost = "~$0.001" if model == "gpt-4o-mini" else "~$0.02"
    st.info(f"{cost} (2 API calls: generate + review)")

    st.markdown("---")
    st.markdown("**Platform Presets**")
    platform = st.selectbox("Posting destination", [
        "General / ATS",
        "LinkedIn (2,600 char limit)",
        "Indeed / Job Board",
        "Internal Requisition",
        "Telegram Channel",
    ])

    st.markdown("---")
    st.markdown("**Quick Stats**")
    st.metric("Avg time to generate", "~18 sec")
    st.metric("Two-pass review", "Enabled")

# ─── Nav ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="vezpr-nav">
    <div class="vezpr-logo">vez<span>pr</span> <span style="font-weight:400;color:#6b7a99;font-size:15px;margin-left:8px;">/ JD Generator</span></div>
    <div class="nav-badge">Beta Feature</div>
</div>
""", unsafe_allow_html=True)

# ─── Page title ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="page-title">
    <h2>Create Job Description</h2>
    <p>Two-pass AI generation → produces specific, filtering job descriptions. Not generic templates.</p>
</div>
""", unsafe_allow_html=True)

# ─── Stepper ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="stepper">
    <div class="step">
        <div class="step-circle active">1</div>
        <div class="step-text active">Role Info</div>
    </div>
    <div class="step-line"></div>
    <div class="step">
        <div class="step-circle active">2</div>
        <div class="step-text active">Tasks & Stack</div>
    </div>
    <div class="step-line"></div>
    <div class="step">
        <div class="step-circle active">3</div>
        <div class="step-text active">Requirements</div>
    </div>
    <div class="step-line"></div>
    <div class="step">
        <div class="step-circle">4</div>
        <div class="step-text">Generate & Review</div>
    </div>
    <div class="step-line"></div>
    <div class="step">
        <div class="step-circle">5</div>
        <div class="step-text">Export to ATS</div>
    </div>
</div>
""", unsafe_allow_html=True)

col_left, col_right = st.columns([1, 1], gap="large")

with col_left:
    # Section 1: Role Info
    st.markdown("""
    <div class="form-section-title">
        <span class="icon">📋</span> Role Information
    </div>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        role_title = st.text_input("Role Title *", placeholder="Backend Engineer (Python)")
        company = st.text_input("Company Name", placeholder="Acme Corp")
    with c2:
        role_type = st.selectbox("Role Type *", list(ROLE_EXTRA.keys()))
        department = st.text_input("Department", placeholder="Engineering / Product / Sales")

    c3, c4 = st.columns(2)
    with c3:
        reports_to = st.text_input("Reports To", placeholder="CTO / VP Engineering")
    with c4:
        location_field = st.text_input("Location / Timezone", placeholder="Remote — UTC+5:30 overlap req.")

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    # Section 2: Context
    st.markdown("""
    <div class="form-section-title">
        <span class="icon">🎯</span> Role Context
    </div>
    """, unsafe_allow_html=True)

    reason = st.text_area(
        "Why did this role open? *",
        placeholder="e.g. Growth — payment system now handles 2M txns/month, monolith can't scale. Need engineer to decompose billing module.",
        height=90,
    )
    tasks = st.text_area(
        "First 90-day tasks (3–5 specific items) *",
        placeholder="1. Design event-driven architecture for transactions module (Kafka + PostgreSQL)\n2. Extract commission engine from monolith into standalone FastAPI service\n3. Set up Locust load testing for top 5 payment endpoints",
        height=140,
    )

    c5, c6 = st.columns(2)
    with c5:
        stack = st.text_area("Production Stack / Toolset", placeholder="Python 3.11, FastAPI, PostgreSQL 15, Redis, AWS ECS", height=90)
    with c6:
        team = st.text_area("Team Context", placeholder="4 backend devs, 1 DevOps, 1 QA. Architecture by team. Async-first.", height=90)

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    # Section 3: Requirements
    st.markdown("""
    <div class="form-section-title">
        <span class="icon">✅</span> Requirements
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-bar">
        ℹ️ LinkedIn data: women apply at 100% match, men at 60%. Keep must-haves to 5 max for pipeline diversity.
    </div>
    """, unsafe_allow_html=True)

    c7, c8 = st.columns(2)
    with c7:
        must_have = st.text_area("Must-Have (max 5) *", placeholder="1. 3+ yrs Python in prod\n2. PostgreSQL at scale\n3. Event-driven patterns\n4. Monolith decomp experience", height=130)
    with c8:
        nice_to_have = st.text_area("Nice to Have (max 5)", placeholder="1. FastAPI in prod\n2. Kafka/RabbitMQ\n3. AWS ECS/RDS\n4. Load testing", height=130)

    c9, c10 = st.columns(2)
    with c9:
        salary = st.text_input("Salary Range", placeholder="$90–120K, reviewed at 6 months")
    with c10:
        conditions = st.text_input("Work Format", placeholder="Remote, 2 syncs/week, 10am–2pm ET overlap")

    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    # Section 4: Filters
    st.markdown("""
    <div class="form-section-title">
        <span class="icon">🚫</span> Filtering Signals
    </div>
    """, unsafe_allow_html=True)

    anti_req = st.text_area(
        "Anti-Requirements — who should NOT apply",
        placeholder="Not a fit if you want a greenfield project with zero legacy, or a role with minimal cross-team communication.",
        height=80,
    )
    anti_patterns = st.text_area(
        "Past hiring mistakes to avoid",
        placeholder="Last hire knew Kafka but no legacy system experience — caused 3-month onboarding delay.",
        height=70,
    )

    st.markdown("<br>", unsafe_allow_html=True)

    if not api_key:
        st.markdown('<div class="warn-bar">⚠️ Enter your OpenAI API key in the sidebar to enable generation.</div>', unsafe_allow_html=True)

    generate_btn = st.button("Generate & Review Job Description →", disabled=not api_key)

# ─── Output column ─────────────────────────────────────────────────────────────
with col_right:
    st.markdown("""
    <div class="form-section-title">
        <span class="icon">📄</span> Generated Output
    </div>
    """, unsafe_allow_html=True)

    output_ph = st.empty()

    if "v_step1" not in st.session_state:
        st.session_state.v_step1 = ""
    if "v_step2" not in st.session_state:
        st.session_state.v_step2 = ""
    if "v_role" not in st.session_state:
        st.session_state.v_role = ""

    if generate_btn:
        missing = []
        if not role_title: missing.append("Role Title")
        if not reason: missing.append("Why role opened")
        if not tasks: missing.append("First 90-day tasks")
        if not must_have: missing.append("Must-have requirements")

        if missing:
            st.error(f"Missing required fields: {', '.join(missing)}")
        else:
            form_data = {
                "role_title": role_title, "role_type": role_type,
                "company": company, "department": department,
                "reports_to": reports_to, "reason": reason,
                "tasks": tasks, "stack": stack or "Not specified",
                "team": team or "Not specified", "must_have": must_have,
                "nice_to_have": nice_to_have or "None", "salary": salary or "Not provided",
                "conditions": conditions or "Not specified", "location": location_field or "Not specified",
                "anti_req": anti_req or "Not specified", "anti_patterns": anti_patterns or "None",
                "platform": platform,
            }

            system_p = GENERATION_SYSTEM + ROLE_EXTRA[role_type]
            context = build_context(form_data)

            with output_ph.container():
                st.markdown("""
                <div class="gen-status">
                    <div class="spinner"></div>
                    Step 1 of 2 — Generating job description from your inputs...
                </div>""", unsafe_allow_html=True)

            try:
                step1 = call_openai(system_p, context, api_key, model)
                st.session_state.v_step1 = step1
                st.session_state.v_role = role_title

                with output_ph.container():
                    st.markdown("""
                    <div class="gen-status">
                        <div class="spinner"></div>
                        Step 2 of 2 — Running critical review pass...
                    </div>""", unsafe_allow_html=True)

                step2 = call_openai(
                    REVIEW_SYSTEM,
                    f"Review and improve:\n\n{step1}",
                    api_key, model
                )
                st.session_state.v_step2 = step2

            except Exception as e:
                st.error(f"API error: {str(e)}")

    if st.session_state.v_step2 or st.session_state.v_step1:
        with output_ph.container():
            tab_final, tab_draft = st.tabs(["✅ Final (Reviewed)", "📝 Draft (Raw)"])

            with tab_final:
                if st.session_state.v_step2:
                    highlighted = st.session_state.v_step2.replace(
                        '[CHANGED]',
                        '<span style="background:#dcfce7;color:#15803d;font-size:10px;font-weight:700;padding:1px 5px;border-radius:3px;margin-left:3px;letter-spacing:0.5px">✓ IMPROVED</span>'
                    )
                    st.markdown(f"""
                    <div class="output-card">
                        <div class="output-toolbar">
                            <span class="output-title">{st.session_state.v_role or 'Job Description'}</span>
                            <span class="badge-reviewed">✓ Reviewed</span>
                        </div>
                        <div class="jd-text">{highlighted}</div>
                        <div class="export-tags">
                            <span class="export-tag">📋 Save to ATS</span>
                            <span class="export-tag">💼 Post to LinkedIn</span>
                            <span class="export-tag">🌐 Job Board</span>
                            <span class="export-tag">📧 Internal Req.</span>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                    st.markdown("<br>", unsafe_allow_html=True)
                    c_dl1, c_dl2 = st.columns(2)
                    with c_dl1:
                        st.download_button(
                            "⬇ Download .txt",
                            data=st.session_state.v_step2,
                            file_name=f"vezpr_jd_{(st.session_state.v_role or 'role').replace(' ','_').lower()}.txt",
                            mime="text/plain",
                            use_container_width=True,
                        )
                    with c_dl2:
                        # Simulate "Save to ATS" — in real Vezpr this would call the ATS API
                        if st.button("💾 Save to ATS (Demo)", use_container_width=True):
                            st.success("✓ Saved to Vezpr ATS — visible in Job Postings")

            with tab_draft:
                if st.session_state.v_step1:
                    st.markdown(f"""
                    <div class="output-card" style="border-color:#fde68a;">
                        <div class="output-toolbar">
                            <span class="output-title" style="color:#92400e;">Draft — Before Review</span>
                            <span class="badge-draft">Draft</span>
                        </div>
                        <div class="jd-text" style="color:#78716c;">{st.session_state.v_step1}</div>
                    </div>
                    """, unsafe_allow_html=True)
    else:
        with output_ph.container():
            st.markdown("""
            <div class="output-card">
                <div class="empty-state">
                    <div class="empty-icon">📄</div>
                    <div class="empty-title">No output yet</div>
                    <div class="empty-sub">
                        Complete the form and click Generate<br>
                        Two AI passes run automatically (~18 sec)
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
