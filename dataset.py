import pandas as pd 
import random

NUM_ROWS = 1000

roles = {
    "Data Engineer": ["Python", "Spark", "SQL", "Kafka", "AWS"],
    "ML Engineer": ["Python", "Machine Learning", "TensorFlow", "Pandas", "Numpy"],
    "Frontend Developer": ["React", "JavaScript", "CSS", "HTML", "TypeScript"],
    "Backend Developer": ["Python", "Django", "SQL", "REST API", "Docker"],
    "Data Analyst": ["Python", "SQL", "Power BI", "Excel", "Tableau"]
}

education_list = [
    "BTech",
    "MTech",
    "BCA",
    "MCA",
    "BSc",
    "MSc"
]

certifications = [
    "AWS",
    "Azure",
    "Google Cloud",
    "Databricks",
    "None"
]

all_skills = [
    "Python","Spark","SQL","Kafka","AWS",
    "Machine Learning","TensorFlow","Pandas","Numpy",
    "React","JavaScript","CSS","HTML","TypeScript",
    "Django","REST API","Docker",
    "Power BI","Excel","Tableau",
    "Java","C++","Git","Linux","Github"
]

data = []

for i in range(NUM_ROWS):

    role = random.choice(list(roles.keys()))

    experience = random.randint(0, 8)

    education = random.choice(education_list)

    cgpa = round(random.uniform(6.0, 9.8), 2)

    projects = random.randint(0, 6)

    internships = random.randint(0, 3)

    certification = random.choice(certifications)

    required_skills = roles[role]

    # Some candidates have poor skill match
    matched_skills = random.sample(
        required_skills,
        random.randint(0, len(required_skills))
    )

    extra_skills = random.sample(
        [s for s in all_skills if s not in matched_skills],
        random.randint(0, 4)
    )

    candidate_skills = list(set(matched_skills + extra_skills))

    skill_match_score = (
        len(set(candidate_skills).intersection(required_skills))
        / len(required_skills)
    )

    score = 0

    # Skills are most important
    score += skill_match_score * 60

    # Experience
    score += min(experience, 5) * 3

    # Projects
    score += projects * 2

    # Internships
    score += internships * 2

    # CGPA
    if cgpa >= 8.5:
        score += 10
    elif cgpa >= 7.5:
        score += 5

    # Certification
    if certification != "None":
        score += 5

    # Education bonus
    if education in ["MTech", "MCA", "MSc"]:
        score += 3

    # Small randomness to simulate recruiter behavior
    score += random.randint(-5, 5)

    selected = 1 if score >= 70 else 0

    data.append([
        i + 1,
        role,
        experience,
        education,
        cgpa,
        ",".join(candidate_skills),
        projects,
        internships,
        certification,
        selected
    ])

df = pd.DataFrame(
    data,
    columns=[
        "Candidate_ID",
        "Role",
        "Experience",
        "Education",
        "CGPA",
        "Skills",
        "Projects",
        "Internships",
        "Certification",
        "Selected"
    ]
)

df.to_csv("resume_dataset.csv", index=False)

print("Dataset Generated Successfully!")
print(df.head())

print("\nClass Distribution:")
print(df["Selected"].value_counts())

print("\nPercentage Distribution:")
print(df["Selected"].value_counts(normalize=True) * 100)