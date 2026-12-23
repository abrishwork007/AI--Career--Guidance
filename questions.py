"""Personal interview questions. Each answer maps to keywords the recommender understands."""

QUESTIONS = [
    {
        "key": "activity",
        "text": "Which activity do you enjoy most in your free time?",
        "options": {
            "Cooking or baking": "cooking food kitchen recipes taste hospitality",
            "Reading, puzzles or research": "research analysis reading puzzles investigation",
            "Sports or fitness": "sports fitness athletics training endurance",
            "Acting, music or storytelling": "acting performance stage storytelling creativity",
            "Building or fixing things": "building construction engineering machines hands-on",
            "Helping or teaching others": "teaching helping people education caring",
            "Drawing or designing": "design art visual creativity drawing",
            "Numbers, money or business": "business finance money numbers accounting trade",
            "Driving or travelling": "driving travel transport vehicles roads",
            "Computers and gadgets": "computers coding technology software programming",
            "Medicine or health topics": "medicine health biology patients science care",
            "Architecture or city planning": "architecture buildings design planning structures",
            "Discipline, teamwork or strategy": "discipline leadership strategy teamwork defence service",
        },
    },
    {
        "key": "subject",
        "text": "Which school subject did you enjoy most?",
        "options": {
            "Mathematics": "mathematics numbers statistics",
            "Biology or Chemistry": "biology chemistry science laboratory",
            "Physics": "physics engineering machines",
            "English or Literature": "storytelling reading communication writing",
            "Arts or Music": "arts drawing music creativity",
            "Economics or Commerce": "economics finance money business",
            "Computer Science": "computer science programming computers",
            "Physical Education": "physical education sports fitness",
        },
    },
    {
        "key": "environment",
        "text": "Where would you most like to work?",
        "options": {
            "Office": "office",
            "Outdoors or in the field": "outdoors field adventure",
            "Hospital or clinic": "hospital clinic patients",
            "Kitchen or restaurant": "kitchen restaurant hands-on",
            "Stage or studio": "stage studio performance",
            "On the road": "on the road travel",
            "Construction site": "construction site hands-on",
            "Military base": "military base defence",
            "Laboratory": "lab laboratory research",
        },
    },
    {
        "key": "work_style",
        "text": "How do you prefer to work?",
        "options": {
            "Alone and focused": "alone focused",
            "In a small team": "small team teamwork",
            "Leading a large group": "leading large teams leadership",
            "Serving customers or the public": "serving customers public",
        },
    },
    {
        "key": "motivation",
        "text": "What matters most to you in a career?",
        "options": {
            "Financial security": "financial security",
            "Creativity and self-expression": "creativity expression",
            "Helping society": "helping society caring",
            "Adventure and variety": "adventure travel",
            "Discipline and service": "discipline service defence",
            "Innovation and technology": "innovation technology",
            "Status and leadership": "status leadership strategy",
        },
    },
    {
        "key": "physical",
        "text": "How do you feel about physical effort at work?",
        "options": {
            "I prefer minimal physical effort": "office",
            "Moderate effort is fine": "moderate",
            "I enjoy high physical endurance": "high endurance",
        },
    },
    {
        "key": "study",
        "text": "How much study time are you willing to commit?",
        "options": {
            "Short course or diploma": "short course diploma",
            "Bachelor's degree": "bachelor's",
            "Long professional training": "long professional training",
        },
    },
]


def answers_to_keywords(answers):
    """Turn {question key: chosen option} into one keyword string for the model."""
    words = []
    for question in QUESTIONS:
        choice = answers.get(question["key"])
        if choice in question["options"]:
            words.append(question["options"][choice])
    return " ".join(words)


def answer_summary(answers):
    """Return {question text: chosen option} for display."""
    return {q["text"]: answers[q["key"]] for q in QUESTIONS if q["key"] in answers}
