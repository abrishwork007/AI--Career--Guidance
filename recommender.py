from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


class CareerRecommender:
    def __init__(self):
        self.model = Pipeline([
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
            ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced"))
        ])
        self.is_trained = False

    def train(self, dataset):
        required = {"profile", "career"}
        if not required.issubset(dataset.columns):
            raise ValueError("Dataset must contain 'profile' and 'career' columns.")
        profiles = dataset["profile"].fillna("")
        # Strip stray whitespace so labels such as " Cybersecurity Analyst" match.
        labels = dataset["career"].astype(str).str.strip()
        self.model.fit(profiles, labels)
        self.is_trained = True

    def recommend(self, profile_text, top_n=3):
        if not self.is_trained:
            raise RuntimeError("Train the recommender before requesting recommendations.")
        probabilities = self.model.predict_proba([profile_text])[0]
        classes = self.model.named_steps["classifier"].classes_
        ranked = sorted(zip(classes, probabilities), key=lambda item: item[1], reverse=True)
        return ranked[:top_n]
