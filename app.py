from flask import Flask, render_template, request
from resume_parser import extract_text_from_pdf
from matcher import match_skills
import os

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        resume = request.files["resume"]
        job_description = request.form["job_description"]

        resume_path = os.path.join(UPLOAD_FOLDER, resume.filename)
        resume.save(resume_path)

        resume_text = extract_text_from_pdf(resume_path)
        result = match_skills(resume_text, job_description)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
