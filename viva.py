"""Three-question viva per career, with keyword feedback for each answer."""

GENERIC_VIVA = [
    {"question": "Why do you want this career?", "keywords": ["because", "interest", "goal", "passion"]},
    {"question": "What skills do you already have that would help you here?", "keywords": ["skill", "experience", "strength"]},
    {"question": "What is one step you will take in the next six months to prepare?", "keywords": ["course", "practice", "learn", "plan"]},
]

VIVA_BANK = {
    "Chef": [
        {"question": "How would you organise your prep and timing for a busy dinner service?", "keywords": ["prep", "timing", "service", "mise en place"]},
        {"question": "How do you keep a kitchen safe and hygienic?", "keywords": ["hygiene", "food safety", "cleaning", "temperature"]},
        {"question": "How would you handle a dish a customer sends back?", "keywords": ["customer", "feedback", "quality", "replace"]},
    ],
    "Business Manager": [
        {"question": "How would you decide between two competing business opportunities?", "keywords": ["data", "risk", "return", "cost"]},
        {"question": "How do you motivate a team that is missing its targets?", "keywords": ["team", "motivate", "goals", "communicate"]},
        {"question": "What does a healthy budget look like to you?", "keywords": ["revenue", "expenses", "profit", "cash flow"]},
    ],
    "Software Developer": [
        {"question": "How would you approach debugging a function that fails only sometimes?", "keywords": ["test", "debug", "log", "reproduce"]},
        {"question": "What is the difference between a stack and a queue?", "keywords": ["lifo", "fifo", "last", "first"]},
        {"question": "How do you keep code maintainable as a project grows?", "keywords": ["modular", "documentation", "refactor", "review"]},
    ],
    "Civil Engineer": [
        {"question": "What factors do you consider when designing a bridge?", "keywords": ["load", "material", "safety", "span"]},
        {"question": "How do you ensure a construction project stays on budget and schedule?", "keywords": ["schedule", "budget", "planning", "contractor"]},
        {"question": "Why is soil testing important before building foundations?", "keywords": ["soil", "foundation", "settlement", "bearing"]},
    ],
    "Actor": [
        {"question": "How do you prepare for a character you know very little about?", "keywords": ["research", "character", "rehearse", "script"]},
        {"question": "How do you handle criticism of your performance?", "keywords": ["feedback", "improve", "director", "learn"]},
        {"question": "What does it take to hold an audience on stage?", "keywords": ["voice", "presence", "timing", "audience"]},
    ],
    "Banker": [
        {"question": "How would you assess whether a customer can repay a loan?", "keywords": ["credit", "income", "risk", "repayment"]},
        {"question": "What is the difference between a savings account and a current account?", "keywords": ["interest", "withdraw", "transactions", "balance"]},
        {"question": "How do you explain a complicated financial product to a customer?", "keywords": ["simple", "explain", "risk", "example"]},
    ],
    "Professional Driver": [
        {"question": "What do you check before starting a long journey?", "keywords": ["fuel", "tyres", "brakes", "maintenance"]},
        {"question": "How do you stay alert on long night drives?", "keywords": ["rest", "break", "alert", "fatigue"]},
        {"question": "What would you do if your vehicle broke down on a highway?", "keywords": ["safety", "hazard", "call", "warning"]},
    ],
    "Scientist": [
        {"question": "How would you design an experiment to test a new hypothesis?", "keywords": ["hypothesis", "control", "variable", "repeat"]},
        {"question": "How do you ensure your research results are reliable?", "keywords": ["reproducible", "data", "peer review", "error"]},
        {"question": "How would you explain your findings to non-scientists?", "keywords": ["simple", "analogy", "explain", "audience"]},
    ],
    "Doctor": [
        {"question": "How would you handle a patient who is anxious about a diagnosis?", "keywords": ["empathy", "explain", "listen", "reassure"]},
        {"question": "What steps would you take when a patient presents with chest pain?", "keywords": ["assess", "ecg", "emergency", "history"]},
        {"question": "Why is patient confidentiality important?", "keywords": ["privacy", "trust", "consent", "law"]},
    ],
    "Architect": [
        {"question": "How do you balance a client's budget with their design wishes?", "keywords": ["budget", "client", "compromise", "requirements"]},
        {"question": "What makes a building sustainable?", "keywords": ["energy", "material", "ventilation", "sustainable"]},
        {"question": "How do you use drawings and models to communicate a design?", "keywords": ["drawing", "model", "plan", "section"]},
    ],
    "Athlete": [
        {"question": "How do you structure a weekly training plan?", "keywords": ["training", "recovery", "intensity", "rest"]},
        {"question": "How do you handle a loss or a poor performance?", "keywords": ["reflect", "coach", "improve", "mindset"]},
        {"question": "What do you do to prevent injuries?", "keywords": ["warm up", "stretch", "rest", "strength"]},
    ],
    "Army Officer": [
        {"question": "How would you lead a team through a stressful, unfamiliar situation?", "keywords": ["lead", "calm", "decision", "team"]},
        {"question": "Why is discipline important in a military unit?", "keywords": ["discipline", "order", "trust", "safety"]},
        {"question": "How do you balance a mission goal with the welfare of your team?", "keywords": ["mission", "welfare", "priority", "responsibility"]},
    ],
    "Data Scientist": [
        {"question": "How would you handle missing values in a dataset?", "keywords": ["impute", "drop", "missing", "analysis"]},
        {"question": "What is overfitting and how do you prevent it?", "keywords": ["overfitting", "validation", "regularization", "generalise"]},
        {"question": "How would you present a data finding to a manager?", "keywords": ["visualise", "insight", "chart", "recommendation"]},
    ],
    "AI Engineer": [
        {"question": "How do you decide which machine learning model to use for a problem?", "keywords": ["model", "data", "baseline", "accuracy"]},
        {"question": "What is the difference between supervised and unsupervised learning?", "keywords": ["labels", "supervised", "unsupervised", "clustering"]},
        {"question": "How would you deploy a trained model into an application?", "keywords": ["deploy", "api", "monitor", "serve"]},
    ],
    "Cybersecurity Analyst": [
        {"question": "How would you respond to a suspected phishing attack?", "keywords": ["report", "isolate", "phishing", "investigate"]},
        {"question": "What is the difference between a firewall and an intrusion detection system?", "keywords": ["firewall", "detect", "block", "monitor"]},
        {"question": "Why is multi-factor authentication important?", "keywords": ["password", "second factor", "account", "security"]},
    ],
    "UI/UX Designer": [
        {"question": "How do you find out what users actually need?", "keywords": ["research", "interview", "user", "test"]},
        {"question": "What makes an interface accessible?", "keywords": ["contrast", "accessibility", "readable", "keyboard"]},
        {"question": "How would you test a prototype before building it?", "keywords": ["prototype", "usability", "feedback", "iterate"]},
    ],
    "Teacher": [
        {"question": "How would you explain a difficult concept to a struggling student?", "keywords": ["example", "simple", "patience", "step"]},
        {"question": "How do you manage a noisy, distracted classroom?", "keywords": ["routine", "rules", "engage", "calm"]},
        {"question": "How do you assess whether your students have learned something?", "keywords": ["assess", "quiz", "feedback", "understanding"]},
    ],
}


def get_viva_questions(career):
    return VIVA_BANK.get(career, GENERIC_VIVA)


def evaluate_answer(answer, keywords):
    """Return (covered keywords, missing keywords, word count) for one answer."""
    text = answer.lower()
    covered = [k for k in keywords if k.lower() in text]
    missing = [k for k in keywords if k.lower() not in text]
    return covered, missing, len(answer.split())
