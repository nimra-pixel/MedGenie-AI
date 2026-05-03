import streamlit as st
from datetime import datetime

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="MedGenie AI",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
#  CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'IBM Plex Sans', sans-serif;
}

/* Background */
.stApp {
    background: #0a0e1a;
    color: #e2e8f0;
}

/* Hide Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }

/* Hero banner */
.hero {
    background: linear-gradient(135deg, #0d1b2a 0%, #112240 50%, #0a192f 100%);
    border: 1px solid #1e3a5f;
    border-radius: 16px;
    padding: 2.5rem 3rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 220px; height: 220px;
    background: radial-gradient(circle, rgba(56,189,248,0.12) 0%, transparent 70%);
    border-radius: 50%;
}
.hero-title {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 2.6rem;
    font-weight: 600;
    color: #38bdf8;
    letter-spacing: -1px;
    margin: 0;
}
.hero-sub {
    color: #94a3b8;
    font-size: 1.05rem;
    margin-top: 0.4rem;
    font-weight: 300;
}
.hero-badge {
    display: inline-block;
    background: rgba(56,189,248,0.1);
    border: 1px solid rgba(56,189,248,0.3);
    color: #38bdf8;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.72rem;
    padding: 3px 10px;
    border-radius: 4px;
    margin-bottom: 0.8rem;
    letter-spacing: 1px;
}

/* Card */
.card {
    background: #0d1b2a;
    border: 1px solid #1e3a5f;
    border-radius: 12px;
    padding: 1.6rem;
    margin-bottom: 1.2rem;
}
.card-title {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.78rem;
    color: #38bdf8;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 0.8rem;
}

/* Risk badge */
.risk-high {
    display: inline-block;
    background: rgba(239,68,68,0.15);
    border: 1.5px solid #ef4444;
    color: #fca5a5;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 1.05rem;
    font-weight: 600;
    padding: 8px 20px;
    border-radius: 8px;
    letter-spacing: 1px;
}
.risk-medium {
    display: inline-block;
    background: rgba(251,146,60,0.15);
    border: 1.5px solid #fb923c;
    color: #fdba74;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 1.05rem;
    font-weight: 600;
    padding: 8px 20px;
    border-radius: 8px;
    letter-spacing: 1px;
}
.risk-low {
    display: inline-block;
    background: rgba(34,197,94,0.15);
    border: 1.5px solid #22c55e;
    color: #86efac;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 1.05rem;
    font-weight: 600;
    padding: 8px 20px;
    border-radius: 8px;
    letter-spacing: 1px;
}

/* Report text */
.report-block {
    background: #060d18;
    border-left: 3px solid #38bdf8;
    border-radius: 0 8px 8px 0;
    padding: 1.2rem 1.4rem;
    font-size: 0.95rem;
    line-height: 1.75;
    color: #cbd5e1;
    white-space: pre-wrap;
    font-family: 'IBM Plex Sans', sans-serif;
}

/* Explainability box */
.explain-box {
    background: rgba(56,189,248,0.06);
    border: 1px dashed rgba(56,189,248,0.3);
    border-radius: 10px;
    padding: 1rem 1.3rem;
    font-size: 0.92rem;
    color: #bae6fd;
    line-height: 1.7;
    font-style: italic;
}

/* Patient card */
.patient-card {
    background: linear-gradient(135deg, #0f2444 0%, #0d1f36 100%);
    border: 1px solid #1e3a5f;
    border-radius: 12px;
    padding: 1.5rem;
    line-height: 1.85;
    font-size: 1rem;
    color: #e2e8f0;
}

/* Divider */
.divider {
    border: none;
    border-top: 1px solid #1e3a5f;
    margin: 1.5rem 0;
}

/* Metric pill */
.metric-row {
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
    margin: 0.8rem 0;
}
.metric-pill {
    background: #112240;
    border: 1px solid #1e3a5f;
    border-radius: 999px;
    padding: 4px 14px;
    font-size: 0.82rem;
    color: #94a3b8;
}
.metric-pill span {
    color: #e2e8f0;
    font-weight: 600;
}

/* Stagger fade-in via Streamlit markdown rendered elements */
.stTabs [data-baseweb="tab-list"] {
    background: #060d18;
    border-radius: 10px;
    border: 1px solid #1e3a5f;
    gap: 4px;
    padding: 4px;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 7px;
    color: #64748b;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.85rem;
}
.stTabs [aria-selected="true"] {
    background: #112240 !important;
    color: #38bdf8 !important;
}
.stTabs [data-baseweb="tab-panel"] {
    padding-top: 1rem;
}

/* Input labels */
label, .stTextInput label, .stTextArea label, .stSlider label {
    color: #94a3b8 !important;
    font-size: 0.88rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.3px;
}

/* Button */
.stButton > button {
    background: linear-gradient(135deg, #0284c7, #0369a1);
    color: white;
    border: none;
    border-radius: 8px;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.95rem;
    font-weight: 600;
    padding: 0.6rem 2rem;
    letter-spacing: 0.5px;
    transition: all 0.2s;
    width: 100%;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #0369a1, #075985);
    transform: translateY(-1px);
    box-shadow: 0 4px 20px rgba(2,132,199,0.35);
}

/* Input widgets */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stNumberInput > div > div > input {
    background: #060d18 !important;
    border: 1px solid #1e3a5f !important;
    border-radius: 8px !important;
    color: #e2e8f0 !important;
    font-family: 'IBM Plex Sans', sans-serif !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #38bdf8 !important;
    box-shadow: 0 0 0 2px rgba(56,189,248,0.15) !important;
}

/* Slider */
.stSlider > div > div > div > div {
    background: #38bdf8 !important;
}

/* Section label */
.section-label {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.7rem;
    color: #475569;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 1rem;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  RISK LOGIC
# ─────────────────────────────────────────────
def calculate_risk(severity: int, symptoms: str) -> tuple[str, str]:
    """
    Returns (risk_level, reason_string).
    Priority: symptom keywords > severity score.
    """
    symptoms_lower = symptoms.lower()
    keyword_hits = []

    HIGH_KEYWORDS = ["chest pain", "chest tightness", "can't breathe",
                     "cannot breathe", "breathing difficulty", "shortness of breath",
                     "difficulty breathing", "heart attack", "stroke", "unconscious",
                     "collapsed", "severe bleeding", "coughing blood"]
    MEDIUM_KEYWORDS = ["fever", "vomiting", "diarrhea", "dizziness",
                       "high temperature", "nausea", "fatigue", "chills",
                       "body ache", "sore throat", "cough"]
    LOW_KEYWORDS = ["headache", "mild pain", "runny nose", "sneezing",
                    "slight discomfort", "minor ache"]

    for kw in HIGH_KEYWORDS:
        if kw in symptoms_lower:
            keyword_hits.append(("High", kw))

    for kw in MEDIUM_KEYWORDS:
        if kw in symptoms_lower and not keyword_hits:
            keyword_hits.append(("Medium", kw))

    for kw in LOW_KEYWORDS:
        if kw in symptoms_lower and not keyword_hits:
            keyword_hits.append(("Low", kw))

    # Determine level
    if severity >= 7 or any(h[0] == "High" for h in keyword_hits):
        risk = "High"
    elif 4 <= severity <= 6 or any(h[0] == "Medium" for h in keyword_hits):
        risk = "Medium"
    else:
        risk = "Low"

    # Build reason
    reasons = []
    if severity >= 7:
        reasons.append(f"severity score is critically high ({severity}/10)")
    elif 4 <= severity <= 6:
        reasons.append(f"severity score is moderate ({severity}/10)")
    else:
        reasons.append(f"severity score is low ({severity}/10)")

    for level, kw in keyword_hits[:2]:
        reasons.append(f'symptom "{kw}" indicates potential {level.lower()} complication')

    reason = "Risk is " + risk + " because " + ", and ".join(reasons) + "."
    return risk, reason


# ─────────────────────────────────────────────
#  GENERATIVE REPORT (simulated LLM)
# ─────────────────────────────────────────────
def generate_report(name: str, age: int, symptoms: str,
                    severity: int, risk: str, reason: str) -> dict:
    """
    Simulates an LLM generating three structured outputs:
      - doctor_report  : formal clinical language
      - risk_explanation: reasoning behind risk tier
      - patient_explanation: plain-language summary
    """
    today = datetime.now().strftime("%B %d, %Y")

    # ── 1. Doctor Report ──────────────────────────────────────────────────────
    urgency_map = {
        "High":   "URGENT — Immediate clinical evaluation recommended.",
        "Medium": "MONITOR — Follow-up within 24–48 hours advised.",
        "Low":    "ROUTINE — Standard care and observation sufficient.",
    }
    action_map = {
        "High": (
            "• Immediate triage and vitals assessment\n"
            "• ECG and blood panel if cardiac symptoms present\n"
            "• IV access and oxygen supplementation as needed\n"
            "• Consult attending physician / specialist without delay"
        ),
        "Medium": (
            "• Full clinical examination within 24 hours\n"
            "• Baseline blood work (CBC, CMP)\n"
            "• Hydration and symptomatic treatment\n"
            "• Reassess if symptoms worsen"
        ),
        "Low": (
            "• Routine outpatient consultation\n"
            "• OTC symptomatic relief as appropriate\n"
            "• Rest and hydration recommended\n"
            "• Return if symptoms persist beyond 5 days"
        ),
    }

    doctor_report = f"""MEDGENIE AI — CLINICAL ASSESSMENT REPORT
{'─'*48}
Report Date  : {today}
Patient Name : {name}
Patient Age  : {age} years
Risk Level   : {risk.upper()}
Status       : {urgency_map[risk]}
{'─'*48}

CHIEF COMPLAINT & SYMPTOM SUMMARY
Patient presents with the following reported symptoms:
{symptoms.strip()}

Severity Score (patient-reported): {severity}/10

CLINICAL ASSESSMENT
Based on symptom analysis and severity scoring, the patient
has been classified under {risk.upper()} risk tier.

{reason}

RECOMMENDED ACTIONS
{action_map[risk]}

{'─'*48}
DISCLAIMER: This report is AI-generated for informational
purposes only and does not constitute medical advice.
Always consult a licensed healthcare professional.
{'─'*48}"""

    # ── 2. Risk Explanation ───────────────────────────────────────────────────
    risk_details = {
        "High": (
            f"The {risk} risk classification for {name} was determined through a "
            f"multi-factor evaluation. The reported severity of {severity}/10 "
            "places this patient in an elevated concern bracket. Additionally, "
            "the symptom profile contains indicators that are clinically associated "
            "with conditions requiring prompt medical intervention. High-risk patients "
            "should not delay seeking professional care, as early intervention "
            "significantly improves outcomes."
        ),
        "Medium": (
            f"The {risk} risk classification for {name} reflects a moderate health "
            f"concern. The severity score of {severity}/10 suggests noticeable "
            "discomfort that warrants timely medical attention. While the symptoms "
            "do not indicate an immediate emergency, they should not be dismissed. "
            "Monitoring symptom progression over the next 24–48 hours is advised, "
            "with a follow-up consultation recommended."
        ),
        "Low": (
            f"The {risk} risk classification for {name} indicates a non-urgent health "
            f"situation. The severity score of {severity}/10 is within the mild range, "
            "and the reported symptoms are consistent with common, self-limiting "
            "conditions. Routine rest, hydration, and over-the-counter remedies are "
            "typically sufficient. However, patients should monitor for any escalation "
            "in severity and seek care if symptoms worsen or persist."
        ),
    }
    risk_explanation = risk_details[risk]

    # ── 3. Patient Explanation ────────────────────────────────────────────────
    friendly_map = {
        "High": (
            f"Hi {name.split()[0]} 👋 — We want you to know that based on what you've "
            f"shared with us, we're a bit concerned about how you're feeling. Your "
            f"symptoms and a pain/discomfort score of {severity} out of 10 suggest "
            "you should see a doctor as soon as possible — today if you can.\n\n"
            "Please don't wait it out. Some of your symptoms could be a sign that "
            "something needs attention quickly. Go to the nearest clinic or emergency "
            "room, or call a healthcare provider right away.\n\n"
            "You're doing the right thing by checking in. Take care of yourself 💙"
        ),
        "Medium": (
            f"Hi {name.split()[0]} 👋 — Thanks for sharing how you're feeling. "
            f"Based on your symptoms and a discomfort level of {severity}/10, "
            "it looks like you're not feeling great but this doesn't seem like an "
            "emergency right now.\n\n"
            "We'd suggest booking a doctor's appointment within the next day or two. "
            "In the meantime, make sure you're resting well, drinking plenty of fluids, "
            "and avoiding stressful activity.\n\n"
            "If things start feeling worse, don't hesitate to seek help sooner. "
            "You've got this! 💛"
        ),
        "Low": (
            f"Hi {name.split()[0]} 👋 — Good news! Based on what you've told us, "
            f"your symptoms appear to be mild (discomfort level: {severity}/10). "
            "This looks like something many people experience and it's usually not "
            "a cause for worry.\n\n"
            "Some simple things that usually help: get good rest, drink plenty of "
            "water, and you might try over-the-counter medicine for relief.\n\n"
            "If you don't feel better in a few days or things get worse, visit a "
            "doctor just to be safe. Take it easy and feel better soon! 💚"
        ),
    }
    patient_explanation = friendly_map[risk]

    return {
        "doctor_report": doctor_report,
        "risk_explanation": risk_explanation,
        "patient_explanation": patient_explanation,
    }


# ─────────────────────────────────────────────
#  APP UI
# ─────────────────────────────────────────────

# Hero
st.markdown("""
<div class="hero">
  <div class="hero-badge">AI-POWERED · HACKATHON EDITION</div>
  <div class="hero-title">🧬 MedGenie AI</div>
  <div class="hero-sub">Context-Aware Medical Report &amp; Explanation System</div>
</div>
""", unsafe_allow_html=True)

# ── Input Section ──────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Patient Intake Form</div>', unsafe_allow_html=True)

col_a, col_b = st.columns([1, 1], gap="large")

with col_a:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">🪪 Patient Details</div>', unsafe_allow_html=True)
    patient_name = st.text_input("Full Name", placeholder="e.g. Sarah Ahmed")
    patient_age  = st.number_input("Age", min_value=1, max_value=120, value=30, step=1)
    st.markdown('</div>', unsafe_allow_html=True)

with col_b:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">🌡️ Symptoms & Severity</div>', unsafe_allow_html=True)
    symptoms = st.text_area(
        "Describe Symptoms",
        placeholder="e.g. fever, headache, chest pain, difficulty breathing...",
        height=100
    )
    severity = st.slider("Severity Level", min_value=0, max_value=10, value=5,
                         help="0 = No discomfort  |  10 = Extreme pain/discomfort")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Generate Button ────────────────────────────────────────────────────────────
_, btn_col, _ = st.columns([1, 2, 1])
with btn_col:
    generate_btn = st.button("⚡ Generate Medical Report")

# ── Results ────────────────────────────────────────────────────────────────────
if generate_btn:
    if not patient_name.strip():
        st.warning("⚠️ Please enter the patient's name before generating a report.")
    elif not symptoms.strip():
        st.warning("⚠️ Please describe the patient's symptoms.")
    else:
        with st.spinner("Analyzing symptoms and generating report…"):
            risk, reason = calculate_risk(severity, symptoms)
            report       = generate_report(patient_name, patient_age,
                                           symptoms, severity, risk, reason)

        st.markdown("<hr class='divider'>", unsafe_allow_html=True)
        st.markdown('<div class="section-label">Assessment Results</div>', unsafe_allow_html=True)

        # Risk level display
        risk_classes = {"High": "risk-high", "Medium": "risk-medium", "Low": "risk-low"}
        risk_icons   = {"High": "🔴", "Medium": "🟠", "Low": "🟢"}
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown(
                f'<div style="text-align:center; margin: 1rem 0;">'
                f'<div class="{risk_classes[risk]}">'
                f'{risk_icons[risk]} &nbsp; {risk.upper()} RISK'
                f'</div></div>',
                unsafe_allow_html=True
            )

        # Meta pills
        st.markdown(
            f'<div class="metric-row" style="justify-content:center;">'
            f'<div class="metric-pill">Patient: <span>{patient_name}</span></div>'
            f'<div class="metric-pill">Age: <span>{patient_age} yrs</span></div>'
            f'<div class="metric-pill">Severity: <span>{severity}/10</span></div>'
            f'<div class="metric-pill">Date: <span>{datetime.now().strftime("%d %b %Y")}</span></div>'
            f'</div>',
            unsafe_allow_html=True
        )

        # Explainability layer
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f'<div class="explain-box">🔍 <strong>AI Reasoning:</strong> {reason}</div>',
                    unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Tabs ──────────────────────────────────────────────────────────────
        tab_doctor, tab_patient = st.tabs(["🏥 Doctor View", "🙋 Patient View"])

        with tab_doctor:
            st.markdown('<div class="card-title">Clinical Report</div>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="report-block">{report["doctor_report"]}</div>',
                unsafe_allow_html=True
            )
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown('<div class="card-title">Risk Level Rationale</div>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="report-block">{report["risk_explanation"]}</div>',
                unsafe_allow_html=True
            )

        with tab_patient:
            st.markdown('<div class="card-title">Your Health Summary</div>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="patient-card">{report["patient_explanation"]}</div>',
                unsafe_allow_html=True
            )
            st.markdown("<br>", unsafe_allow_html=True)
            st.info("💡 **Remember:** This is an AI-generated summary. "
                    "Always consult a qualified doctor for medical decisions.", icon="ℹ️")

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown(
    '<div style="text-align:center; color:#334155; font-size:0.78rem; '
    'font-family:\'IBM Plex Mono\',monospace;">'
    'MedGenie AI · Hackathon Build · For Demonstration Purposes Only'
    '</div>',
    unsafe_allow_html=True
)
