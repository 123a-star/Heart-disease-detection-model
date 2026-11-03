import streamlit as st
import requests
import pandas as pd
import altair as alt
from pathlib import Path

# ================= CONFIG =================

st.set_page_config(
    page_title="HeartCare AI | Heart Disease Detection",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded",
)

API_URL = "http://127.0.0.1:8000"

BASE_DIR = Path(__file__).resolve().parent
IMAGE_PATH = BASE_DIR / "assets" / "heart_hero.jpg"

# Palette (all text/background pairs are high-contrast)
NAVY = "#0B2545"
TEAL = "#0E8C8C"
TEAL_DARK = "#0A6B6B"
BLUE = "#1D6FB8"
RED = "#C62839"
GREEN = "#1B8A4B"
AMBER = "#B7791F"
INK = "#12263F"
MUTED = "#52667A"
LINE = "#DCE5EE"
BG = "#F3F7FA"

NAV_ITEMS = {
    "Dashboard": "🏠  Dashboard",
    "New Prediction": "🩺  New Prediction",
    "Prediction History": "📋  Prediction History",
    "About Project": "ℹ️  About Project",
}

if "nav" not in st.session_state:
    st.session_state["nav"] = "Dashboard"


def go_to(page_name: str):
    st.session_state["nav"] = page_name


# ================= CSS =================

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], .stApp {{
    font-family: 'Plus Jakarta Sans', 'Segoe UI', sans-serif;
}}

.stApp {{
    background: {BG};
    color: {INK};
}}

#MainMenu, footer {{ visibility: hidden; }}
header[data-testid="stHeader"] {{ background: transparent; }}

.block-container {{
    max-width: 1320px;
    padding: 1.6rem 2.4rem 3rem 2.4rem;
}}

/* ---------- Typography (main area) ---------- */
.stApp h1, .stApp h2, .stApp h3, .stApp h4 {{
    color: {NAVY} !important;
    font-weight: 800 !important;
    letter-spacing: -0.01em;
}}
.stApp .stMarkdown p, .stApp label, .stApp .stCaption, .stApp li {{
    color: {INK};
}}
[data-testid="stCaptionContainer"] {{ color: {MUTED} !important; }}

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, {NAVY} 0%, #0F3460 100%);
    border-right: none;
}}
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3, [data-testid="stSidebar"] p,
[data-testid="stSidebar"] span, [data-testid="stSidebar"] div,
[data-testid="stSidebar"] label {{
    color: #FFFFFF;
}}
[data-testid="stSidebar"] hr {{ border-color: rgba(255,255,255,0.15); }}

.brand {{
    display: flex; align-items: center; gap: 12px;
    padding: 6px 4px 4px 4px;
}}
.brand-icon {{
    width: 42px; height: 42px; border-radius: 12px;
    background: #FFFFFF; display: flex; align-items: center;
    justify-content: center; font-size: 22px;
}}
.brand-name {{ color: #FFFFFF; font-size: 19px; font-weight: 800; line-height: 1.1; }}
.brand-sub  {{ color: #A9C2DB; font-size: 12px; font-weight: 500; }}

/* Sidebar nav as pills */
[data-testid="stSidebar"] [role="radiogroup"] {{ gap: 6px; }}
[data-testid="stSidebar"] [role="radiogroup"] label {{
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 12px;
    padding: 11px 14px;
    width: 100%;
    cursor: pointer;
    transition: background .15s ease, border-color .15s ease;
}}
[data-testid="stSidebar"] [role="radiogroup"] label:hover {{
    background: rgba(255,255,255,0.14);
}}
[data-testid="stSidebar"] [role="radiogroup"] label > div:first-child {{ display: none; }}
[data-testid="stSidebar"] [role="radiogroup"] label p {{
    color: #FFFFFF !important;
    font-size: 15px; font-weight: 600;
}}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {{
    background: #FFFFFF;
    border-color: #FFFFFF;
}}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) p {{
    color: {NAVY} !important;
    font-weight: 800;
}}

.status-pill {{
    display: flex; align-items: center; gap: 10px;
    padding: 10px 14px; border-radius: 12px;
    font-size: 14px; font-weight: 700;
}}
.status-on  {{ background: #DDF5E7; color: #0E5B31; }}
.status-off {{ background: #FDE3E6; color: #8E1B2A; }}
.status-dot {{ width: 10px; height: 10px; border-radius: 50%; }}
.status-on .status-dot  {{ background: #1FAE60; }}
.status-off .status-dot {{ background: #D93A4C; }}

/* ---------- Hero ---------- */
.hero {{
    position: relative; overflow: hidden;
    background: linear-gradient(115deg, {NAVY} 0%, #0F4C75 55%, {TEAL} 100%);
    border-radius: 22px;
    padding: 36px 40px;
    min-height: 270px;
    display: flex; flex-direction: column; justify-content: center;
}}
.hero-badge {{
    display: inline-block; width: fit-content;
    background: #FFFFFF; color: {TEAL_DARK};
    border-radius: 999px; padding: 6px 14px;
    font-size: 13px; font-weight: 700; margin-bottom: 16px;
}}
.hero h1 {{
    color: #FFFFFF !important;
    font-size: 38px; line-height: 1.15; margin: 0 0 12px 0;
}}
.hero .hero-text {{
    color: #E4F1FB; font-size: 15px; line-height: 1.75; max-width: 520px;
}}
.hero svg {{
    position: absolute; left: 0; right: 0; bottom: 0; width: 100%; height: 90px;
    opacity: 0.55;
}}

/* ---------- KPI cards ---------- */
.kpi {{
    background: #FFFFFF;
    border: 1px solid {LINE};
    border-radius: 16px;
    padding: 20px 22px;
    display: flex; align-items: center; gap: 16px;
    box-shadow: 0 2px 10px rgba(11,37,69,0.05);
}}
.kpi-icon {{
    width: 52px; height: 52px; border-radius: 14px;
    display: flex; align-items: center; justify-content: center;
    font-size: 24px; flex-shrink: 0;
}}
.kpi-blue  .kpi-icon {{ background: #E2EFFB; }}
.kpi-red   .kpi-icon {{ background: #FDE6E9; }}
.kpi-green .kpi-icon {{ background: #DFF4E8; }}
.kpi-label {{ color: {MUTED}; font-size: 13px; font-weight: 600; }}
.kpi-value {{ color: {NAVY}; font-size: 30px; font-weight: 800; line-height: 1.15; }}

/* ---------- Cards ---------- */
.card {{
    background: #FFFFFF;
    border: 1px solid {LINE};
    border-radius: 16px;
    padding: 22px 24px;
    box-shadow: 0 2px 10px rgba(11,37,69,0.05);
}}
.card-title {{ color: {NAVY}; font-size: 18px; font-weight: 800; margin-bottom: 4px; }}
.card-desc  {{ color: {MUTED}; font-size: 14px; line-height: 1.6; }}

.step-row {{ display: flex; gap: 14px; margin-top: 16px; }}
.step {{
    flex: 1; background: {BG}; border: 1px solid {LINE};
    border-radius: 12px; padding: 14px;
}}
.step-title {{ color: {NAVY}; font-weight: 700; font-size: 14px; }}
.step-desc  {{ color: {MUTED}; font-size: 13px; margin-top: 2px; }}

/* ---------- Form ---------- */
[data-testid="stForm"] {{
    background: #FFFFFF;
    border: 1px solid {LINE};
    border-radius: 18px;
    padding: 26px 28px;
    box-shadow: 0 2px 10px rgba(11,37,69,0.05);
}}
.form-heading {{
    display: flex; align-items: center; gap: 10px;
    color: {NAVY}; font-size: 17px; font-weight: 800;
    margin: 4px 0 14px 0;
}}
.form-heading .tag {{
    background: #E1F3F3; color: {TEAL_DARK};
    border-radius: 8px; padding: 4px 10px; font-size: 12px; font-weight: 700;
}}

.stTextInput label, .stNumberInput label, .stSelectbox label,
.stSlider label, .stDateInput label {{
    color: {NAVY} !important; font-weight: 700 !important; font-size: 13px !important;
}}

.stNumberInput input, .stTextInput input {{
    background: #FFFFFF !important;
    color: {INK} !important;
    -webkit-text-fill-color: {INK} !important;
    border: 1.5px solid #BFCCDA !important;
    border-radius: 10px !important;
    min-height: 44px;
    font-weight: 600;
}}
.stNumberInput > div > div, .stTextInput > div > div {{
    background: #FFFFFF !important; border-radius: 10px !important;
}}
.stNumberInput button {{
    background: #EEF3F8 !important; color: {NAVY} !important;
    border: none !important;
}}
.stNumberInput button svg {{ fill: {NAVY} !important; color: {NAVY} !important; }}

.stSelectbox div[data-baseweb="select"] > div {{
    background: #FFFFFF !important;
    border: 1.5px solid #BFCCDA !important;
    border-radius: 10px !important;
    min-height: 44px;
}}
.stSelectbox div[data-baseweb="select"] span,
.stSelectbox div[data-baseweb="select"] div {{
    color: {INK} !important; font-weight: 600;
}}
.stSelectbox svg {{ fill: {NAVY} !important; }}

/* Dropdown menu list */
div[data-baseweb="popover"] ul, div[data-baseweb="menu"] {{
    background: #FFFFFF !important;
}}
div[data-baseweb="popover"] li, div[data-baseweb="menu"] li {{
    background: #FFFFFF !important; color: {INK} !important;
}}
div[data-baseweb="popover"] li:hover, div[data-baseweb="menu"] li:hover,
div[data-baseweb="popover"] li[aria-selected="true"] {{
    background: #E6F2F2 !important; color: {NAVY} !important;
}}

/* ---------- Buttons (white text on solid colour, always visible) ---------- */
.stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {{
    background: linear-gradient(135deg, {TEAL} 0%, {BLUE} 100%) !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 12px !important;
    min-height: 50px;
    font-size: 15px !important;
    font-weight: 700 !important;
    box-shadow: 0 6px 16px rgba(14,140,140,0.28);
    transition: transform .15s ease, box-shadow .15s ease;
}}
.stButton > button p, .stFormSubmitButton > button p, .stDownloadButton > button p,
.stButton > button span, .stFormSubmitButton > button span {{
    color: #FFFFFF !important; font-weight: 700 !important;
}}
.stButton > button:hover, .stFormSubmitButton > button:hover,
.stDownloadButton > button:hover {{
    transform: translateY(-1px);
    box-shadow: 0 9px 22px rgba(14,140,140,0.36);
    color: #FFFFFF !important;
}}
.stButton > button:focus-visible, .stFormSubmitButton > button:focus-visible {{
    outline: 3px solid #9ED8D8; outline-offset: 2px;
}}

/* ---------- Metrics ---------- */
[data-testid="stMetric"] {{
    background: #FFFFFF; padding: 18px 20px;
    border: 1px solid {LINE}; border-radius: 14px;
    box-shadow: 0 2px 10px rgba(11,37,69,0.05);
}}
[data-testid="stMetricLabel"], [data-testid="stMetricLabel"] p {{
    color: {MUTED} !important; font-weight: 600;
}}
[data-testid="stMetricValue"] {{ color: {NAVY} !important; font-weight: 800; }}

/* ---------- Result ---------- */
.result {{
    background: #FFFFFF; border: 1px solid {LINE};
    border-radius: 18px; padding: 26px 28px; margin-top: 8px;
    box-shadow: 0 4px 16px rgba(11,37,69,0.07);
}}
.result-pos {{ border-left: 8px solid {RED}; }}
.result-neg {{ border-left: 8px solid {GREEN}; }}
.result-title {{ font-size: 26px; font-weight: 800; margin-bottom: 4px; }}
.result-pos .result-title {{ color: {RED}; }}
.result-neg .result-title {{ color: {GREEN}; }}
.result-sub {{ color: {MUTED}; font-size: 14px; }}

.badge {{
    display: inline-block; border-radius: 999px;
    padding: 5px 14px; font-size: 13px; font-weight: 700; margin-top: 12px;
}}
.badge-low  {{ background: #DFF4E8; color: #0E5B31; }}
.badge-mid  {{ background: #FFF0D1; color: #7A4A06; }}
.badge-high {{ background: #FDE3E6; color: #8E1B2A; }}

.meter-label {{
    display: flex; justify-content: space-between;
    color: {NAVY}; font-weight: 700; font-size: 14px; margin: 20px 0 8px 0;
}}
.meter {{
    height: 14px; background: #E6EDF4; border-radius: 999px; overflow: hidden;
}}
.meter-fill {{ height: 100%; border-radius: 999px; }}

.disclaimer {{
    background: #FFF6E0; border: 1px solid #F1D9A0; color: #5C3D05;
    border-radius: 12px; padding: 12px 16px; font-size: 13px; margin-top: 18px;
}}

/* ---------- Streamlit alerts ---------- */
[data-testid="stAlert"] {{ border-radius: 12px; }}
[data-testid="stAlert"] p {{ color: inherit !important; }}

/* ---------- Image ---------- */
[data-testid="stImage"] img {{ border-radius: 18px; object-fit: cover; }}

/* ---------- Dataframe ---------- */
[data-testid="stDataFrame"] {{
    border: 1px solid {LINE}; border-radius: 14px; overflow: hidden;
}}

[data-testid="stVerticalBlockBorderWrapper"]:not(:has([data-testid="stForm"])) {{
    background: #FFFFFF;
    border: 1px solid {LINE} !important;
    border-radius: 16px !important;
    padding: 8px 10px;
    box-shadow: 0 2px 10px rgba(11,37,69,0.05);
}}

hr {{ border-color: {LINE}; }}

.footer {{
    text-align: center; color: {MUTED};
    font-size: 13px; padding-top: 28px;
}}
</style>
""", unsafe_allow_html=True)


# ================= HELPERS =================

def check_api() -> bool:
    try:
        response = requests.get(API_URL, timeout=3)
        return response.status_code < 500
    except requests.RequestException:
        return False


def get_history():
    try:
        response = requests.get(f"{API_URL}/api/history", timeout=10)
        response.raise_for_status()
        return response.json()
    except (requests.RequestException, ValueError):
        return None


def kpi_card(icon: str, label: str, value, tone: str) -> str:
    return f"""
    <div class="kpi kpi-{tone}">
        <div class="kpi-icon">{icon}</div>
        <div>
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
        </div>
    </div>
    """


def risk_level(prob: float):
    if prob < 30:
        return "Low risk", "badge-low", GREEN
    if prob < 60:
        return "Moderate risk", "badge-mid", AMBER
    return "High risk", "badge-high", RED


def form_heading(tag: str, title: str):
    st.markdown(
        f'<div class="form-heading"><span class="tag">{tag}</span>{title}</div>',
        unsafe_allow_html=True,
    )


ECG_SVG = """
<svg viewBox="0 0 1200 90" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
  <polyline fill="none" stroke="#FFFFFF" stroke-width="2.5" stroke-linejoin="round"
    points="0,55 140,55 170,55 185,20 205,80 225,10 245,55 330,55 480,55 510,55 525,25
            545,78 565,12 585,55 680,55 820,55 850,55 865,22 885,80 905,8 925,55 1010,55 1200,55"/>
</svg>
"""
ECG_SVG = " ".join(ECG_SVG.split())


# ================= SIDEBAR =================

with st.sidebar:
    st.markdown(
        """
        <div class="brand">
            <div class="brand-icon">❤️</div>
            <div>
                <div class="brand-name">HeartCare AI</div>
                <div class="brand-sub">Heart disease detection</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.divider()

    page = st.radio(
        "Navigation",
        list(NAV_ITEMS.keys()),
        format_func=lambda key: NAV_ITEMS[key],
        key="nav",
        label_visibility="collapsed",
    )

    st.divider()

    if check_api():
        st.markdown(
            '<div class="status-pill status-on"><span class="status-dot"></span>Backend connected</div>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<div class="status-pill status-off"><span class="status-dot"></span>Backend offline</div>',
            unsafe_allow_html=True,
        )

    st.write("")
    st.caption("Built with FastAPI, Streamlit and SQLite")


# ================= DASHBOARD =================

if page == "Dashboard":

    hero_col, img_col = st.columns([1.7, 1], gap="large") if IMAGE_PATH.exists() else (st.container(), None)

    with hero_col:
        st.markdown(
            f"""
            <div class="hero">
                <div class="hero-badge">AI-powered health analysis</div>
                <h1>Heart Disease<br>Detection System</h1>
                <div class="hero-text">
                    Enter a patient's health parameters and get an instant
                    machine learning estimate. Every result is saved so you
                    can review it later.
                </div>
                {ECG_SVG}
            </div>
            """,
            unsafe_allow_html=True,
        )

    if img_col is not None:
        with img_col:
            st.image(str(IMAGE_PATH), use_container_width=True)

    st.write("")

    history = get_history() or []
    total = len(history)
    disease_count = sum(1 for x in history if x.get("prediction") == 1)
    normal_count = total - disease_count

    k1, k2, k3 = st.columns(3, gap="medium")
    k1.markdown(kpi_card("🧾", "Total predictions", total, "blue"), unsafe_allow_html=True)
    k2.markdown(kpi_card("⚠️", "Disease predicted", disease_count, "red"), unsafe_allow_html=True)
    k3.markdown(kpi_card("✅", "No disease predicted", normal_count, "green"), unsafe_allow_html=True)

    st.write("")

    left, right = st.columns([1.35, 1], gap="large")

    with left:
        st.markdown(
            """
            <div class="card">
                <div class="card-title">Start a new patient analysis</div>
                <div class="card-desc">
                    Fill in three short sections and the model returns a
                    prediction with an estimated probability.
                </div>
                <div class="step-row">
                    <div class="step">
                        <div class="step-title">Basic details</div>
                        <div class="step-desc">Age, sex, chest pain</div>
                    </div>
                    <div class="step">
                        <div class="step-title">Clinical readings</div>
                        <div class="step-desc">BP, cholesterol, heart rate</div>
                    </div>
                    <div class="step">
                        <div class="step-title">ECG and extras</div>
                        <div class="step-desc">ECG, slope, vessels, thal</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.write("")
        st.button(
            "Start new prediction",
            use_container_width=True,
            on_click=go_to,
            args=("New Prediction",),
        )

    with right:
        with st.container(border=True):
            st.markdown('<div class="card-title">Prediction split</div>', unsafe_allow_html=True)
            if total > 0:
                chart_df = pd.DataFrame(
                    {
                        "Result": ["Disease", "No disease"],
                        "Count": [disease_count, normal_count],
                    }
                )
                donut = (
                    alt.Chart(chart_df)
                    .mark_arc(innerRadius=55, outerRadius=90)
                    .encode(
                        theta="Count:Q",
                        color=alt.Color(
                            "Result:N",
                            scale=alt.Scale(domain=["Disease", "No disease"], range=[RED, GREEN]),
                            legend=alt.Legend(orient="bottom", title=None, labelColor=INK, labelFontSize=13),
                        ),
                        tooltip=["Result", "Count"],
                    )
                    .properties(height=250)
                    .configure(background="#FFFFFF")
                    .configure_view(strokeWidth=0)
                )
                st.altair_chart(donut, use_container_width=True)
            else:
                st.markdown(
                    '<div class="card-desc" style="padding:18px 0;">No predictions yet. '
                    'Run your first analysis to see the split here.</div>',
                    unsafe_allow_html=True,
                )


# ================= NEW PREDICTION =================

elif page == "New Prediction":

    st.title("New patient prediction")
    st.write("Enter the patient's health parameters below, then run the analysis.")

    if not check_api():
        st.error("The backend is offline. Start FastAPI, then try again.")

    yes_no = {0: "No", 1: "Yes"}

    with st.form("patient_form"):

        form_heading("Step 1", "Basic information")
        c1, c2, c3 = st.columns(3)
        with c1:
            age = st.number_input("Age (years)", min_value=1, max_value=120, value=55)
        with c2:
            sex_label = st.selectbox("Sex", ["Male", "Female"])
        with c3:
            cp = st.selectbox("Chest pain type (cp)", [0, 1, 2, 3])

        st.divider()

        form_heading("Step 2", "Clinical measurements")
        c1, c2, c3 = st.columns(3)
        with c1:
            trestbps = st.number_input("Resting blood pressure (mm Hg)", min_value=1.0, value=140.0)
        with c2:
            chol = st.number_input("Cholesterol (mg/dl)", min_value=0.0, value=250.0)
        with c3:
            fbs = st.selectbox("Fasting blood sugar > 120 mg/dl", [0, 1], format_func=lambda v: yes_no[v])

        c1, c2, c3 = st.columns(3)
        with c1:
            thalach = st.number_input("Maximum heart rate (bpm)", min_value=1.0, value=150.0)
        with c2:
            exang = st.selectbox("Exercise induced angina", [0, 1], format_func=lambda v: yes_no[v])
        with c3:
            oldpeak = st.number_input("Oldpeak (ST depression)", value=1.5, step=0.1)

        st.divider()

        form_heading("Step 3", "ECG and additional parameters")
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            restecg = st.selectbox("Resting ECG", [0, 1, 2])
        with c2:
            slope = st.selectbox("Slope", [0, 1, 2])
        with c3:
            ca = st.selectbox("Major vessels (ca)", [0, 1, 2, 3, 4])
        with c4:
            thal = st.selectbox("Thal", [3, 6, 7])

        st.write("")
        submitted = st.form_submit_button("Analyze heart health", use_container_width=True)

    if submitted:

        patient_data = {
            "age": age,
            "sex": 1 if sex_label == "Male" else 0,
            "cp": cp,
            "trestbps": trestbps,
            "chol": chol,
            "fbs": fbs,
            "restecg": restecg,
            "thalach": thalach,
            "exang": exang,
            "oldpeak": oldpeak,
            "slope": slope,
            "ca": ca,
            "thal": thal,
        }

        try:
            with st.spinner("Analyzing patient information..."):
                response = requests.post(f"{API_URL}/api/predict", json=patient_data, timeout=15)
            response.raise_for_status()
            result = response.json()

            prediction = result["prediction"]
            prob = float(result["disease_probability"])
            level_text, badge_cls, bar_color = risk_level(prob)

            if prediction == 1:
                box_cls, title, sub = (
                    "result-pos",
                    "Heart disease detected",
                    "The model predicts a positive result for this patient.",
                )
            else:
                box_cls, title, sub = (
                    "result-neg",
                    "No heart disease detected",
                    "The model predicts a negative result for this patient.",
                )

            st.write("")
            st.markdown(
                f"""
                <div class="result {box_cls}">
                    <div class="result-title">{title}</div>
                    <div class="result-sub">{sub}</div>
                    <span class="badge {badge_cls}">{level_text}</span>
                    <div class="meter-label">
                        <span>Estimated disease probability</span>
                        <span>{prob:.1f}%</span>
                    </div>
                    <div class="meter">
                        <div class="meter-fill" style="width:{min(max(prob, 0), 100)}%; background:{bar_color};"></div>
                    </div>
                    <div class="disclaimer">
                        Educational ML estimate only. This is not a medical diagnosis
                        or a clinically validated risk assessment.
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            m1, m2 = st.columns(2)
            m1.metric("Prediction class", prediction)
            m2.metric("Disease probability", f"{prob:.1f}%")

        except (requests.RequestException, KeyError, ValueError) as error:
            st.error(f"Prediction failed: {error}")


# ================= HISTORY =================

elif page == "Prediction History":

    st.title("Prediction history")
    st.write("Review every prediction generated so far.")

    top_l, top_r = st.columns([1, 4])
    with top_l:
        if st.button("Refresh records", use_container_width=True):
            st.rerun()

    records = get_history()

    if records is None:
        st.error("Unable to reach the backend API. Make sure FastAPI is running.")

    elif len(records) == 0:
        st.info("No prediction records yet. Run a new prediction to see it here.")

    else:
        df = pd.DataFrame(records)

        k1, k2, k3 = st.columns(3, gap="medium")
        k1.markdown(kpi_card("🧾", "Total records", len(df), "blue"), unsafe_allow_html=True)
        k2.markdown(
            kpi_card("⚠️", "Disease predicted", int((df["prediction"] == 1).sum()), "red"),
            unsafe_allow_html=True,
        )
        k3.markdown(
            kpi_card("✅", "No disease predicted", int((df["prediction"] == 0).sum()), "green"),
            unsafe_allow_html=True,
        )

        st.write("")

        view = st.selectbox("Show", ["All records", "Disease predicted", "No disease predicted"])
        if view == "Disease predicted":
            df_view = df[df["prediction"] == 1]
        elif view == "No disease predicted":
            df_view = df[df["prediction"] == 0]
        else:
            df_view = df

        if "created_at" in df_view.columns:
            df_view = df_view.copy()
            df_view["created_at"] = pd.to_datetime(df_view["created_at"])

        st.dataframe(df_view, use_container_width=True, hide_index=True)

        csv = df_view.to_csv(index=False).encode("utf-8")
        st.download_button(
            "Download history as CSV",
            data=csv,
            file_name="prediction_history.csv",
            mime="text/csv",
        )


# ================= ABOUT =================

elif page == "About Project":

    st.title("About HeartCare AI")
    st.write(
        "HeartCare AI is an academic machine learning application "
        "for binary heart disease prediction."
    )

    c1, c2, c3 = st.columns(3, gap="medium")
    for col, icon, name, tech in [
        (c1, "🖥️", "Frontend", "Streamlit"),
        (c2, "⚙️", "Backend", "FastAPI"),
        (c3, "🗄️", "Database", "SQLite"),
    ]:
        col.markdown(
            f"""
            <div class="card">
                <div style="font-size:26px;">{icon}</div>
                <div class="card-desc" style="margin-top:6px;">{name}</div>
                <div class="card-title" style="margin-top:2px;">{tech}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")

    m1, m2 = st.columns([1.4, 1], gap="large")

    with m1:
        st.markdown(
            """
            <div class="card">
                <div class="card-title">Machine learning model</div>
                <div class="card-desc">
                    The application uses a Logistic Regression pipeline trained on
                    the Cleveland subset of the UCI Heart Disease dataset.
                </div>
                <div class="step-row">
                    <div class="step">
                        <div class="step-title">Class 0</div>
                        <div class="step-desc">No heart disease</div>
                    </div>
                    <div class="step">
                        <div class="step-title">Class 1</div>
                        <div class="step-desc">Heart disease</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with m2:
        if IMAGE_PATH.exists():
            st.image(str(IMAGE_PATH), caption="HeartCare AI", use_container_width=True)

    st.write("")
    st.markdown(
        """
        <div class="disclaimer">
            This project is for educational purposes only. It must not be used
            for clinical diagnosis or treatment decisions.
        </div>
        """,
        unsafe_allow_html=True,
    )


# ================= FOOTER =================

st.markdown(
    '<div class="footer">HeartCare AI · Academic machine learning project</div>',
    unsafe_allow_html=True,
)
