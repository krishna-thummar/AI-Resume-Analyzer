from skill_extractor import extract_skills

def match_skills(resume_text, job_description):
    resume_skills = set(extract_skills(resume_text))
    job_skills = set(extract_skills(job_description))

    matched_skills = resume_skills.intersection(job_skills)
    missing_skills = job_skills - resume_skills
    

    if len(job_skills) == 0:
        match_percentage = 0
    else:
        match_percentage = (len(matched_skills) / len(job_skills)) * 100

    return {
        "match_percentage": round(match_percentage, 2),
        "matched_skills": list(matched_skills),
        "missing_skills": list(missing_skills)
    }


# Test block
if __name__ == "__main__":
    resume_text = """
    I have experience in Python, SQL, Flask, Git and Pandas.
    """

    job_description = """
    Looking for a Python Developer with Flask, SQL, Machine Learning and Git.
    """

    result = match_skills(resume_text, job_description)
    print(result)
