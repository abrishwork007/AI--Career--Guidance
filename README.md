# AI Career Guidance & Skill Recommendation System

A Streamlit-based student career guidance project using a TF-IDF and Logistic Regression classifier.

## Project files
All Python files and `career_dataset.csv` are kept in the repository root. No `src` or `data` folder is required.

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Install dependencies:

   `python -m pip install -r requirements.txt`

4. Start the app:

   `python -m streamlit run app.py`

## Deploy on Streamlit Community Cloud
1. Push all project files to a GitHub repository.
2. In Streamlit Community Cloud, choose the repository.
3. Set the main file path to `app.py`.
4. Deploy.

## How it works
1. The student answers personal questions about activities, subjects, work environment, work style, motivation, physical effort and study commitment.
2. A TF-IDF + Logistic Regression model ranks 17 careers (for example Chef, Banker, Professional Driver, Scientist, Doctor, Architect, Athlete, Army Officer, Civil Engineer).
3. The app shows the top matches, learning resources, and a three-question viva for the best-fit career, with keyword feedback on the answers.

## Dataset note
`career_dataset.csv` contains about 120 synthetic starter profiles (about 7 per career) for demonstration. Replace or expand it with a properly sourced dataset for stronger model performance.
