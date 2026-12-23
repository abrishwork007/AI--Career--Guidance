import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from questions import QUESTIONS
from student_profile import StudentProfile
from recommender import CareerRecommender
from courses import CourseRecommender
from analytics import CareerAnalytics
from viva import get_viva_questions, evaluate_answer
from styles import apply_luxury_theme, header, divider, best_match_card
from facts import get_fact
from voice import speak_button

st.set_page_config(page_title="AI Career Guidance System", page_icon="🎓", layout="wide")
apply_luxury_theme()

DATA_PATH = "career_dataset.csv"


@st.dialog("Did you know?")
def show_fact_popup(career):
    st.markdown(f"### {career}")
    fact = get_fact(career)
    st.write(fact)
    speak_button(f"Did you know? {fact}")
    if st.button("Close"):
        st.rerun()


@st.cache_resource
def load_recommender():
    data = pd.read_csv(DATA_PATH)
    model = CareerRecommender()
    model.train(data)
    return model


header(
    "AI Career Guidance",
    "Answer a few personal questions and discover the career paths that suit you.",
)

try:
    recommender = load_recommender()
except Exception as exc:
    st.error(f"Could not load the career dataset: {exc}")
    st.info("Make sure career_dataset.csv is in the same folder as app.py.")
    st.stop()

if "result" not in st.session_state:
    st.session_state.result = None

with st.form("interview_form"):
    st.subheader("1. About you")
    name = st.text_input("Full name")
    education = st.selectbox("Education level", ["Intermediate", "Bachelor's", "Master's", "Other"])
    field = st.text_input("Current field / major", placeholder="e.g. Computer Science")

    st.subheader("2. Your interests")
    answers = {}
    for question in QUESTIONS:
        answers[question["key"]] = st.selectbox(
            question["text"], list(question["options"].keys()), key=f"q_{question['key']}"
        )
    submitted = st.form_submit_button("Discover my career")

if submitted:
    if not name.strip():
        st.warning("Please enter your name.")
    else:
        profile = StudentProfile(name.strip(), education, field.strip(), answers)
        ranked = recommender.recommend(profile.to_text(), top_n=3)
        st.session_state.result = {
            "name": profile.name,
            "profile": profile.to_dict(),
            "ranked": ranked,
            "viva_feedback": None,
        }
        show_fact_popup(ranked[0][0])

result = st.session_state.result
if result:
    top_career, top_score = result["ranked"][0]
    divider()
    st.markdown(f"### Welcome, {result['name']}")
    best_match_card(top_career, top_score * 100)

    st.subheader("3. Your profile")
    st.write(result["profile"])

    st.subheader("4. Recommended careers")
    result_df = pd.DataFrame(result["ranked"], columns=["Career", "Match Score"])
    result_df["Match Score"] = (result_df["Match Score"] * 100).round(1)
    st.dataframe(result_df, use_container_width=True)

    st.subheader("5. Suggested learning resources")
    course_recommender = CourseRecommender()
    for career, _ in result["ranked"]:
        st.markdown(f"**{career}**")
        for course in course_recommender.get_courses(career):
            st.write(f"- {course}")

    st.subheader("6. Career match visualization")
    fig = CareerAnalytics.plot_matches(result_df)
    st.pyplot(fig)
    plt.close(fig)

    divider()
    st.subheader(f"7. Viva: {top_career}")
    st.write("Answer these three questions. We'll show which key points your answers cover.")
    viva_questions = get_viva_questions(top_career)
    with st.form("viva_form"):
        viva_answers = []
        for i, item in enumerate(viva_questions, start=1):
            viva_answers.append(st.text_area(f"Q{i}. {item['question']}", key=f"viva_{i}", height=100))
        viva_submitted = st.form_submit_button("Submit viva answers")

    if viva_submitted:
        feedback = []
        for item, answer in zip(viva_questions, viva_answers):
            if not answer.strip():
                feedback.append({"question": item["question"], "empty": True})
                continue
            covered, missing, words = evaluate_answer(answer, item["keywords"])
            feedback.append({
                "question": item["question"],
                "covered": covered,
                "missing": missing,
                "words": words,
            })
        st.session_state.result["viva_feedback"] = feedback

    if result.get("viva_feedback"):
        st.subheader("Viva feedback")
        for i, fb in enumerate(result["viva_feedback"], start=1):
            st.markdown(f"**Q{i}. {fb['question']}**")
            if fb.get("empty"):
                st.warning("No answer given.")
            else:
                if fb["covered"]:
                    st.success("Covered: " + ", ".join(fb["covered"]))
                if fb["missing"]:
                    st.info("Consider mentioning: " + ", ".join(fb["missing"]))
                if fb["words"] < 15:
                    st.caption("Try a fuller answer (a few sentences).")

    divider()
    st.caption("These recommendations are educational guidance, not a guarantee of employment.")
