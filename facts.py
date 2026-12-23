"""One 'Did you know?' fact per career, shown in a popup after the result."""

CAREER_FACTS = {
    "Chef": "Many professional kitchens still use the brigade system, a chain of command first formalised in French cuisine.",
    "Business Manager": "Good managers spend much of their time communicating and coordinating, not just making decisions.",
    "Software Developer": "Ada Lovelace wrote what is often called the first computer algorithm in the 1840s, long before modern computers.",
    "Civil Engineer": "Some Roman roads and aqueducts still exist today, showing how long well-built structures can last.",
    "Actor": "Many actors train their voice and movement as hard as they study their lines.",
    "Banker": "Early forms of banking existed in ancient Mesopotamia and Rome, thousands of years ago.",
    "Professional Driver": "Long-haul drivers in many countries must follow strict rules on how many hours they can drive without rest.",
    "Scientist": "Penicillin was discovered by accident in 1928 when Alexander Fleming noticed mould killing bacteria in a dish.",
    "Doctor": "The Hippocratic Oath, which doctors still refer to, dates back to ancient Greece.",
    "Architect": "The Parthenon in Athens is still studied by architects for its proportions and optical refinements.",
    "Athlete": "Recovery, sleep and nutrition are a large part of an athlete's training, not only time on the field.",
    "Army Officer": "Officers are trained in decision-making under pressure, not only in combat skills.",
    "Data Scientist": "A large share of a data scientist's time often goes into cleaning and preparing data before any modelling.",
    "AI Engineer": "The term 'artificial intelligence' was coined for a research workshop held at Dartmouth in 1956.",
    "Cybersecurity Analyst": "The Morris Worm, one of the first widely known internet worms, spread across computers in 1988.",
    "UI/UX Designer": "Good design often goes unnoticed; people only notice an interface when something is hard to use.",
    "Teacher": "Research suggests that testing yourself on material helps memory more than simply re-reading it.",
}


def get_fact(career):
    return CAREER_FACTS.get(career, "Every career starts with curiosity and a willingness to learn.")
