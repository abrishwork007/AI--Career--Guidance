class CourseRecommender:
    COURSE_MAP = {
        "Chef": ["Culinary Fundamentals", "Food Safety and Hygiene", "Baking and Pastry Basics"],
        "Business Manager": ["Principles of Management", "Business Finance Basics", "Business Communication"],
        "Software Developer": ["Object-Oriented Programming", "Data Structures and Algorithms", "Web Development Fundamentals"],
        "Civil Engineer": ["Structural Analysis Basics", "Construction Management", "Surveying Fundamentals"],
        "Actor": ["Acting Fundamentals", "Voice and Speech Training", "Script Analysis"],
        "Banker": ["Banking Fundamentals", "Financial Accounting", "Credit Risk Basics"],
        "Professional Driver": ["Defensive Driving", "Vehicle Maintenance Basics", "Road Safety and Logistics"],
        "Scientist": ["Research Methods", "Laboratory Techniques", "Statistics for Research"],
        "Doctor": ["Human Anatomy and Physiology", "Clinical Skills", "Medical Ethics"],
        "Architect": ["Architectural Design Studio", "Building Materials", "Architectural CAD"],
        "Athlete": ["Strength and Conditioning", "Sports Nutrition", "Sports Psychology"],
        "Army Officer": ["Leadership and Command", "Military Strategy Basics", "Physical Fitness Training"],
        "Data Scientist": ["Python for Data Science", "Statistics and Data Analysis", "Machine Learning Fundamentals"],
        "AI Engineer": ["Python Programming", "Machine Learning", "Deep Learning Fundamentals"],
        "Cybersecurity Analyst": ["Computer Networks", "Linux Fundamentals", "Introduction to Cybersecurity"],
        "UI/UX Designer": ["Design Principles", "Figma for Beginners", "User Research Fundamentals"],
        "Teacher": ["Teaching Methods", "Classroom Management", "Educational Psychology"],
    }

    def get_courses(self, career):
        return self.COURSE_MAP.get(career, [
            "Communication Skills",
            "Problem Solving",
            "Professional Development",
        ])
