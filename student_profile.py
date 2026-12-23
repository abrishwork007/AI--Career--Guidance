from questions import answers_to_keywords, answer_summary


class StudentProfile:
    def __init__(self, name, education, field, answers):
        self.name = name
        self.education = education
        self.field = field
        self.answers = answers  # {question key: chosen option}

    def to_text(self):
        """Text fed to the recommender."""
        return " ".join([self.education, self.field, answers_to_keywords(self.answers)])

    def to_dict(self):
        data = {"Name": self.name, "Education": self.education, "Field": self.field}
        data.update(answer_summary(self.answers))
        return data
