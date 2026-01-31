import spacy

# Load English NLP model
nlp = spacy.load("en_core_web_sm")

# Common skills list (mini version)
SKILLS_DB = [
    "python", "java", "c", "c++", "sql", "mysql",
    "html", "css", "javascript", "flask", "django",
    "machine learning", "deep learning",
    "data analysis", "pandas", "numpy",
    "git", "github", "api", "fastapi"
]

def extract_skills(text):
    text = text.lower()
    skills_found = set()

    for skill in SKILLS_DB:
        if skill in text:
            skills_found.add(skill)

    return list(skills_found)


# Test block
if __name__ == "__main__":
    sample_text = """
    I have experience in Python, SQL, Flask and Git.
    Also worked with Pandas and Machine Learning.
    """
    print(extract_skills(sample_text))
