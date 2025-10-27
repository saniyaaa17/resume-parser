from flask import Flask, render_template, request, redirect, url_for
import os
from database import log_resume, get_resumes
import pdfplumber
import spacy

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

nlp = spacy.load("en_core_web_sm")

@app.route('/')
def home():
    return redirect(url_for('upload_resume'))

@app.route('/upload', methods=['GET', 'POST'])
def upload_resume():
    if request.method == 'POST':
        file = request.files['resume']
        if file and file.filename.endswith('.pdf'):
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
            log_resume(file.filename)
            text = extract_text(filepath)
            parsed = parse_resume(text)
            return render_template('result.html', parsed=parsed, filename=file.filename)
    return render_template('upload.html')

def extract_text(filepath):
    text = ""
    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

def parse_resume(text):
    doc = nlp(text)
    names = [ent.text for ent in doc.ents if ent.label_ == "PERSON"]
    skills = [token.text for token in doc if token.pos_ == "NOUN"]
    return {"names": names, "skills": list(set(skills))[:10]}

if __name__ == "__main__":
    print("🚀 Starting Resume Parser App...")
    app.run(debug=True)

