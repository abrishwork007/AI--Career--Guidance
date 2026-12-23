import streamlit as st

LUXURY_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;700&family=Inter:wght@300;400;500;600&display=swap');

:root {
  --gold: #C9A227;
  --gold-light: #E0BE4F;
  --ivory: #F5F0E6;
  --charcoal: #0E0E10;
  --card: #17161A;
  --line: rgba(201, 162, 39, 0.35);
}

html, body, [class*="css"] {
  font-family: 'Inter', sans-serif;
  color: var(--ivory);
}

.stApp {
  background: radial-gradient(circle at top, #1B1A1F 0%, var(--charcoal) 60%);
}

h1, h2, h3 {
  font-family: 'Cormorant Garamond', serif !important;
  color: var(--ivory) !important;
  letter-spacing: 0.02em;
}

[data-testid="stForm"] {
  background: var(--card);
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: 2rem;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.45);
}

div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div,
textarea {
  background: #101014 !important;
  border: 1px solid rgba(201, 162, 39, 0.25) !important;
  border-radius: 8px !important;
  color: var(--ivory) !important;
}

label, .stMarkdown p {
  color: #D9D2C3;
}

.stButton > button,
[data-testid="stFormSubmitButton"] button {
  background: linear-gradient(135deg, var(--gold-light), #B8921E);
  color: var(--charcoal) !important;
  border: none;
  border-radius: 999px;
  padding: 0.6rem 2.2rem;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.stButton > button:hover,
[data-testid="stFormSubmitButton"] button:hover {
  filter: brightness(1.08);
}

[data-testid="stAlert"] {
  border-radius: 10px;
}

hr {
  border-color: var(--line) !important;
}

div[data-testid="stDataFrame"] {
  border: 1px solid var(--line);
  border-radius: 12px;
  overflow: hidden;
}

.lux-header {
  text-align: center;
  padding: 1.5rem 0 0.5rem;
}

.lux-kicker {
  color: var(--gold);
  letter-spacing: 0.35em;
  text-transform: uppercase;
  font-size: 0.75rem;
  font-weight: 500;
}

.lux-title {
  font-family: 'Cormorant Garamond', serif;
  font-size: 2.8rem;
  font-weight: 700;
  color: var(--gold);
  margin: 0.3rem 0;
}

.lux-subtitle {
  color: #BDB6A5;
  font-weight: 300;
}

.lux-divider {
  height: 1px;
  background: linear-gradient(90deg, transparent, var(--gold), transparent);
  margin: 1.5rem 0;
}

.lux-best {
  border: 1px solid var(--gold);
  border-radius: 14px;
  padding: 1.2rem 1.5rem;
  background: linear-gradient(180deg, rgba(201, 162, 39, 0.14), rgba(201, 162, 39, 0.02));
  box-shadow: 0 0 30px rgba(201, 162, 39, 0.12);
}

.lux-best .lux-kicker {
  font-size: 0.7rem;
}

.lux-best-career {
  font-family: 'Cormorant Garamond', serif;
  font-size: 2rem;
  font-weight: 700;
  color: var(--ivory);
}
</style>
"""


def apply_luxury_theme():
    st.markdown(LUXURY_CSS, unsafe_allow_html=True)


def header(title, subtitle):
    st.markdown(
        f"""<div class="lux-header">
<div class="lux-kicker">Career Intelligence</div>
<div class="lux-title">{title}</div>
<div class="lux-subtitle">{subtitle}</div>
</div>
<div class="lux-divider"></div>""",
        unsafe_allow_html=True,
    )


def divider():
    st.markdown('<div class="lux-divider"></div>', unsafe_allow_html=True)


def best_match_card(career, score):
    st.markdown(
        f"""<div class="lux-best">
<div class="lux-kicker">Best Fit For You</div>
<div class="lux-best-career">{career}</div>
<div class="lux-subtitle">Match score: {score:.1f}%</div>
</div>""",
        unsafe_allow_html=True,
    )
