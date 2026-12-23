import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from questions import QUESTIONS
from student_profile import StudentProfile
from recommender import CareerRecommender
from courses import CourseRecommender
from analytics import CareerAnalytics
from viva import get_viva_questions, evaluate_answer

st.set_page_config(page_title="AI Career Guidance System", page_icon="🎓", layout="wide")

DATA_PATH = "career_dataset.csv"


@st.cache_resource
def load_recommender():
    data = pd.read_csv(DATA_PATH)
    model = CareerRecommender()
    model.train(data)
    return model


st.title("🎓 AI Career Guidance & Skill Recommendation System")
st.write("Answer a few personal questions about yourself and we'll suggest career paths that fit you.")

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

    st.subheader("2. Tell us about your interests")
    answers = {}
    for question in QUESTIONS:
        answers[question["key"]] = st.selectbox(
            question["text"], list(question["options"].keys()), key=f"q_{question['key']}"
        )
    submitted = st.form_submit_button("Recommend Careers")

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

result = st.session_state.result
if result:
    top_career = result["ranked"][0][0]
    st.success(f"Career recommendations for {result['name']}")

    st.subheader("3. Your Profile")
    st.write(result["profile"])

    st.subheader("4. Recommended Careers")
    result_df = pd.DataFrame(result["ranked"], columns=["Career", "Match Score"])
    result_df["Match Score"] = (result_df["Match Score"] * 100).round(1)
    st.dataframe(result_df, use_container_width=True)
    st.caption(f"Best fit: **{top_career}**")

    st.subheader("5. Suggested Learning Resources")
    course_recommender = CourseRecommender()
    for career, _ in result["ranked"]:
        st.markdown(f"**{career}**")
        for course in course_recommender.get_courses(career):
            st.write(f"- {course}")

    st.subheader("6. Career Match Visualization")
    fig = CareerAnalytics.plot_matches(result_df)
    st.pyplot(fig)
    plt.close(fig)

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

    st.caption("Note: These recommendations are educational guidance, not a guarantee of employment.")
