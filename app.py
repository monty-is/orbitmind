from flask import Flask, render_template, request, jsonify
from groq import Groq
import os

app = Flask(__name__)
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
MODEL = "llama-3.3-70b-versatile"

# ── SPPU Syllabus ──────────────────────────────────────────────────────────────
SYLLABUS = {
    "Computer Engineering": {
        "FY": ["Engineering Mathematics I", "Engineering Physics", "Engineering Chemistry",
               "Basic Electrical Engineering", "Engineering Mechanics", "Programming in C",
               "Engineering Graphics", "Workshop Practice"],
        "SY": ["Data Structures", "Digital Electronics", "Discrete Mathematics",
               "Object Oriented Programming (Java)", "Computer Organization & Architecture",
               "Database Management Systems", "Microprocessors", "Software Engineering"],
        "TY": ["Operating Systems", "Computer Networks", "Theory of Computation",
               "Compiler Design", "Artificial Intelligence", "Machine Learning",
               "Web Technology", "Design & Analysis of Algorithms"],
        "BE": ["Deep Learning", "Cloud Computing", "Cyber Security",
               "Big Data Analytics", "Internet of Things", "Distributed Systems",
               "Software Project Management", "Capstone Project"]
    },
    "IT Engineering": {
        "FY": ["Engineering Mathematics I", "Engineering Physics", "Basic Electronics",
               "Programming Fundamentals", "Communication Skills", "Engineering Graphics"],
        "SY": ["Data Structures & Algorithms", "Database Systems", "Computer Networks",
               "Object Oriented Programming", "Web Development", "Linux Administration"],
        "TY": ["Software Engineering", "Information Security", "Mobile Application Development",
               "Cloud Infrastructure", "Data Mining", "ERP Systems"],
        "BE": ["Blockchain Technology", "DevOps", "Natural Language Processing",
               "Advanced Web Frameworks", "IT Project Management", "Capstone Project"]
    },
    "Electronics & Telecom": {
        "FY": ["Engineering Mathematics I", "Engineering Physics", "Basic Electronics",
               "Electric Circuits", "Engineering Drawing", "Workshop"],
        "SY": ["Analog Electronics", "Digital Circuits", "Signals & Systems",
               "Electromagnetic Fields", "Electronic Measurements", "Network Analysis"],
        "TY": ["Communication Engineering", "VLSI Design", "Microcontrollers",
               "Digital Signal Processing", "Control Systems", "Antenna Theory"],
        "BE": ["Wireless Communication", "Embedded Systems", "Optical Fiber Communication",
               "Satellite Communication", "Advanced DSP", "Capstone Project"]
    },
    "Mechanical Engineering": {
        "FY": ["Engineering Mathematics I", "Engineering Physics", "Engineering Mechanics",
               "Basic Thermodynamics", "Engineering Drawing", "Workshop Practice"],
        "SY": ["Strength of Materials", "Fluid Mechanics", "Manufacturing Processes",
               "Theory of Machines", "Material Science", "Thermodynamics"],
        "TY": ["Heat Transfer", "Machine Design", "CAD/CAM", "Industrial Engineering",
               "Dynamics of Machinery", "Metrology & Quality Control"],
        "BE": ["Finite Element Analysis", "Robotics & Automation", "Refrigeration & AC",
               "Power Plant Engineering", "Operations Research", "Capstone Project"]
    },
    "AI & Data Science": {
        "FY": ["Engineering Mathematics I", "Engineering Physics", "Programming in Python",
               "Basic Electronics", "Statistics & Probability", "Engineering Graphics",
               "Communication Skills", "Workshop Practice"],
        "SY": ["Data Structures & Algorithms", "Database Management Systems",
               "Machine Learning Fundamentals", "Linear Algebra & Calculus",
               "Data Visualization", "Object Oriented Programming",
               "Probability & Statistics", "Python for Data Science"],
        "TY": ["Deep Learning", "Natural Language Processing", "Big Data Technologies",
               "Computer Vision", "Reinforcement Learning", "Data Mining & Warehousing",
               "Business Intelligence", "Cloud Computing for AI"],
        "BE": ["Generative AI & LLMs", "MLOps & Model Deployment", "AI Ethics & Governance",
               "Advanced Computer Vision", "Time Series Analysis", "AI for Healthcare",
               "Explainable AI (XAI)", "Capstone AI Project"]
    }
}

# ── 25 SPPU Affiliated Colleges ────────────────────────────────────────────────
COLLEGES = {
    "Ajeenkya DY Patil School of Engineering": {
        "short": "ADYPSOE",
        "address": "D Y Patil Knowledge City Campus, Charholi Road, Lohegaon, Pune - 411047",
        "established": "2010",
        "naac": "B++",
        "phone": "020-35037922",
        "color": "#003087",
        "accent": "#FFD700",
        "logo_text": "ADYPSOE",
        "tagline": "Inspiring Excellence in Engineering"
    },
    "College of Engineering Pune (COEP)": {
        "short": "COEP",
        "address": "Wellesley Road, Shivajinagar, Pune - 411005",
        "established": "1854",
        "naac": "A+",
        "phone": "020-25507000",
        "color": "#8B0000",
        "accent": "#FFD700",
        "logo_text": "COEP",
        "tagline": "Pioneering Engineering Education Since 1854"
    },
    "Vishwakarma Institute of Technology (VIT)": {
        "short": "VIT Pune",
        "address": "666, Upper Indiranagar, Bibwewadi, Pune - 411037",
        "established": "1983",
        "naac": "A",
        "phone": "020-24265000",
        "color": "#00457C",
        "accent": "#E87722",
        "logo_text": "VIT",
        "tagline": "Excellence Through Innovation"
    },
    "Pune Institute of Computer Technology (PICT)": {
        "short": "PICT",
        "address": "Survey No. 27, Near Trimurti Chowk, Bharati Vidyapeeth Campus, Dhankawadi, Pune - 411043",
        "established": "1983",
        "naac": "A",
        "phone": "020-24371101",
        "color": "#1A237E",
        "accent": "#FF6F00",
        "logo_text": "PICT",
        "tagline": "Committed to Excellence in Technical Education"
    },
    "Pimpri Chinchwad College of Engineering (PCCoE)": {
        "short": "PCCoE",
        "address": "Sector 26, Pradhikaran, Nigdi, Pune - 411044",
        "established": "1999",
        "naac": "A",
        "phone": "020-27653500",
        "color": "#004D40",
        "accent": "#FFC107",
        "logo_text": "PCCoE",
        "tagline": "Freedom Through Education"
    },
    "MIT College of Engineering (MITCOE)": {
        "short": "MITCOE",
        "address": "S.No. 124, MIT College Campus, Paud Road, Kothrud, Pune - 411038",
        "established": "1983",
        "naac": "A+",
        "phone": "020-25434342",
        "color": "#B71C1C",
        "accent": "#FFF9C4",
        "logo_text": "MITCOE",
        "tagline": "Leaders in Technical Education"
    },
    "Symbiosis Institute of Technology (SIT)": {
        "short": "SIT Pune",
        "address": "Symbiosis International University, Lavale, Off Mumbai-Bangalore Highway, Pune - 412115",
        "established": "2008",
        "naac": "A+",
        "phone": "020-61936300",
        "color": "#4A148C",
        "accent": "#F9A825",
        "logo_text": "SIT",
        "tagline": "Vasudhaiva Kutumbakam"
    },
    "JSPM's Rajarshi Shahu College of Engineering (RSCOE)": {
        "short": "JSPM RSCOE",
        "address": "S.No. 80, Pune-Mumbai Bypass Highway, Tathawade, Pune - 411033",
        "established": "2001",
        "naac": "B++",
        "phone": "020-22933423",
        "color": "#01579B",
        "accent": "#FFA000",
        "logo_text": "RSCOE",
        "tagline": "Shaping Tomorrow's Engineers"
    },
    "Sinhgad College of Engineering (SCOE)": {
        "short": "SCOE",
        "address": "44/1, Vadgaon (Bk), Off Sinhgad Road, Pune - 411041",
        "established": "1999",
        "naac": "A",
        "phone": "020-24351878",
        "color": "#1B5E20",
        "accent": "#FFD600",
        "logo_text": "SCOE",
        "tagline": "Quality Technical Education for All"
    },
    "Bharati Vidyapeeth College of Engineering (BVCOE)": {
        "short": "BVCOE",
        "address": "Bharati Vidyapeeth Deemed University, Dhankawadi, Pune - 411043",
        "established": "1983",
        "naac": "A",
        "phone": "020-24372601",
        "color": "#880E4F",
        "accent": "#FFF9C4",
        "logo_text": "BVCOE",
        "tagline": "Inspiring Minds, Shaping Futures"
    },
    "MAEER's MIT College (MCoE)": {
        "short": "MCoE",
        "address": "Survey No. 124, Paud Road, Kothrud, Pune - 411038",
        "established": "1983",
        "naac": "A++",
        "phone": "020-25434342",
        "color": "#BF360C",
        "accent": "#E3F2FD",
        "logo_text": "MCoE",
        "tagline": "Education for Life"
    },
    "Zeal College of Engineering & Research (ZCOER)": {
        "short": "ZCOER",
        "address": "Survey No. 36, Pune-Solapur Road, Narhe, Pune - 411041",
        "established": "2007",
        "naac": "A",
        "phone": "020-24392200",
        "color": "#006064",
        "accent": "#FFA726",
        "logo_text": "ZCOER",
        "tagline": "Zeal for Excellence"
    },
    "Army Institute of Technology (AIT)": {
        "short": "AIT Pune",
        "address": "Alandi Road, Dighi, Pune - 411015",
        "established": "1994",
        "naac": "A",
        "phone": "020-27157534",
        "color": "#1A237E",
        "accent": "#FF8F00",
        "logo_text": "AIT",
        "tagline": "Discipline, Dedication, Development"
    },
    "Indira College of Engineering & Management (ICEM)": {
        "short": "ICEM",
        "address": "Gat No. 86/3, New Mumbai-Pune Highway, Parandwadi, Pune - 410506",
        "established": "2009",
        "naac": "B+",
        "phone": "02114-668200",
        "color": "#4527A0",
        "accent": "#FDD835",
        "logo_text": "ICEM",
        "tagline": "Empowering Future Innovators"
    },
    "D.Y. Patil College of Engineering, Akurdi (DYPCOE)": {
        "short": "DYPCOE",
        "address": "Sector 29, Akurdi, Pune - 411044",
        "established": "1984",
        "naac": "A",
        "phone": "020-27653221",
        "color": "#1565C0",
        "accent": "#FFB300",
        "logo_text": "DYPCOE",
        "tagline": "Excellence in Technical Education"
    },
    "Vishwakarma Institute of Information Technology (VIIT)": {
        "short": "VIIT",
        "address": "Survey No. 2/3/4, Kondhwa (Budruk), Pune - 411048",
        "established": "2002",
        "naac": "A",
        "phone": "020-26932622",
        "color": "#00695C",
        "accent": "#FFCA28",
        "logo_text": "VIIT",
        "tagline": "Innovation Through Technology"
    },
    "Modern College of Engineering (MCE)": {
        "short": "MCE Pune",
        "address": "1, Shivajinagar, Pune - 411005",
        "established": "1999",
        "naac": "B++",
        "phone": "020-25535612",
        "color": "#37474F",
        "accent": "#FFD740",
        "logo_text": "MCE",
        "tagline": "Shaping Modern Engineers"
    },
    "NBN Sinhgad School of Engineering (NBNSSOE)": {
        "short": "NBNSSOE",
        "address": "S.No. 44/1, Ambegaon (Bk), Pune - 411041",
        "established": "2004",
        "naac": "B+",
        "phone": "020-24251020",
        "color": "#2E7D32",
        "accent": "#FFC107",
        "logo_text": "NBNSSOE",
        "tagline": "Building Futures with Knowledge"
    },
    "Genba Sopanrao Moze College of Engineering (GSMCOE)": {
        "short": "GSMCOE",
        "address": "Survey No. 1, Balewadi, Baner, Pune - 411045",
        "established": "2008",
        "naac": "B+",
        "phone": "020-27291111",
        "color": "#5D4037",
        "accent": "#FFEE58",
        "logo_text": "GSMCOE",
        "tagline": "Empowering Through Education"
    },
    "Trinity Academy of Engineering (TAE)": {
        "short": "TAE Pune",
        "address": "Gat No. 901, Shikrapur, Pune - 412208",
        "established": "2010",
        "naac": "B+",
        "phone": "02137-616200",
        "color": "#283593",
        "accent": "#FF8F00",
        "logo_text": "TAE",
        "tagline": "Trinity of Knowledge, Skills & Values"
    },
    "Alard College of Engineering & Management (ACEM)": {
        "short": "ACEM",
        "address": "Marunje Road, Near Hinjewadi Phase-I, Pune - 412115",
        "established": "2009",
        "naac": "B+",
        "phone": "020-22959100",
        "color": "#00838F",
        "accent": "#FFD54F",
        "logo_text": "ACEM",
        "tagline": "Learn Today, Lead Tomorrow"
    },
    "JSPM's Imperial College of Engineering (ICE)": {
        "short": "JSPM ICE",
        "address": "Gat No. 720/1, Wagholi, Pune - 412207",
        "established": "2008",
        "naac": "B+",
        "phone": "020-27051170",
        "color": "#0D47A1",
        "accent": "#FFA726",
        "logo_text": "ICE",
        "tagline": "Imperial Standards in Education"
    },
    "Marathwada Mitra Mandal's College of Engineering (MMCOE)": {
        "short": "MMCOE",
        "address": "Survey No. 18, Karvenagar, Pune - 411052",
        "established": "1984",
        "naac": "A",
        "phone": "020-25433160",
        "color": "#4E342E",
        "accent": "#FDD835",
        "logo_text": "MMCOE",
        "tagline": "Engineering Excellence, Human Values"
    },
    "Savitribai Phule Pune University (Engineering Dept)": {
        "short": "SPPU",
        "address": "Ganeshkhind Road, Pune - 411007",
        "established": "1949",
        "naac": "A+",
        "phone": "020-25601099",
        "color": "#4A148C",
        "accent": "#FFD600",
        "logo_text": "SPPU",
        "tagline": "Dnyan Deo Dhana Jo — जे का रंजले गांजले"
    },
    "Cummins College of Engineering for Women (CCEW)": {
        "short": "CCEW",
        "address": "Karvenagar, Pune - 411052",
        "established": "1991",
        "naac": "A+",
        "phone": "020-25431863",
        "color": "#880E4F",
        "accent": "#F8BBD0",
        "logo_text": "CCEW",
        "tagline": "Empowering Women in Engineering"
    }
}

LEVEL_PROMPTS = {
    "FY": "First Year student — very simple language, everyday analogies, no jargon. Be encouraging.",
    "SY": "Second Year student — moderate technical terms, explain them, use basic coding/tech examples.",
    "TY": "Third Year student — full technical language, discuss architecture, trade-offs, implementations.",
    "BE": "Final Year student — industry practices, system design, research-level deep thinking."
}

def call_groq(system_prompt, user_prompt, max_tokens=2500):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        max_tokens=max_tokens
    )
    return response.choices[0].message.content

# ── Routes ─────────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/syllabus")
def get_syllabus():
    return jsonify(SYLLABUS)

@app.route("/colleges")
def get_colleges():
    college_list = []
    for name, info in COLLEGES.items():
        college_list.append({"name": name, **info})
    return jsonify(college_list)

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        question = data.get("question", "").strip()
        level = data.get("level", "SY")
        branch = data.get("branch", "Computer Engineering")
        history = data.get("history", [])
        if not question:
            return jsonify({"error": "Question cannot be empty."}), 400
        system = f"""You are OrbitMind, an AI tutor for SPPU {branch} students.
Level: {level} — {LEVEL_PROMPTS.get(level, '')}
Always end with 💡 Key Takeaway. Use markdown. Be concise (150-300 words)."""
        messages = [{"role": "system", "content": system}]
        for h in history[-6:]:
            messages.append({"role": h["role"], "content": h["content"]})
        messages.append({"role": "user", "content": question})
        response = client.chat.completions.create(model=MODEL, messages=messages, max_tokens=1000)
        return jsonify({"answer": response.choices[0].message.content})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/generate/notes", methods=["POST"])
def generate_notes():
    try:
        data = request.get_json()
        subject, topic, level, branch = data.get("subject",""), data.get("topic",""), data.get("level","SY"), data.get("branch","Computer Engineering")
        college = data.get("college", "")
        system = f"You are an expert SPPU {branch} professor. Level: {level} — {LEVEL_PROMPTS.get(level,'')}. Create well-structured SPPU-aligned study notes in markdown."
        prompt = f"""Create comprehensive SPPU study notes for {branch} {level}:
Subject: {subject} | Topic: {topic}
College: {college}

# 📚 {topic} — Study Notes
*Subject: {subject} | Branch: {branch} | Year: {level} | SPPU Pattern*
---
## 1. Introduction & Importance
## 2. Key Definitions & Terminology
## 3. Core Concepts (with diagrams described in text)
## 4. Detailed Theory with Examples
## 5. Step-by-step Algorithms (if applicable)
## 6. Real-World Applications
## 7. Previous Year SPPU Questions on this Topic
## 8. Common Mistakes & Misconceptions
## 9. Quick Revision Bullet Points
## 10. 💡 Key Takeaway

Make it exam-ready for SPPU {level} pattern."""
        return jsonify({"result": call_groq(system, prompt)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/generate/assignment", methods=["POST"])
def generate_assignment():
    try:
        data = request.get_json()
        subject, topic, level, branch = data.get("subject",""), data.get("topic",""), data.get("level","SY"), data.get("branch","Computer Engineering")
        college = data.get("college", "")
        college_info = COLLEGES.get(college, {})
        header = f"""# 📝 ASSIGNMENT
**{college or 'College Name'}**
*Affiliated to Savitribai Phule Pune University (SPPU)*
---
| Field | Details |
|-------|---------|
| **Subject** | {subject} |
| **Branch** | {branch} |
| **Year/Semester** | {level} |
| **Topic** | {topic} |
| **Academic Year** | 2024-25 |
| **Max Marks** | 25 |
---"""
        system = f"You are an SPPU {branch} professor creating a professional assignment. Follow SPPU examination pattern exactly."
        prompt = f"""{header}

Now generate the assignment questions in SPPU pattern:

## Section A — Short Answer Questions (2 Marks Each) [Attempt Any 5]
[Generate 7 questions on {topic}]

## Section B — Medium Answer Questions (5 Marks Each) [Attempt Any 3]
[Generate 4 questions on {topic}]

## Section C — Long Answer / Descriptive (10 Marks Each) [Attempt Any 1]
[Generate 2 questions on {topic}]

## Section D — Case Study / Practical Application (8 Marks)
[1 real-world scenario question on {topic}]

---
*Include expected answer guidelines/hints for each question.*
*Follow SPPU {level} {branch} syllabus exactly.*"""
        return jsonify({"result": call_groq(system, prompt)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/generate/report", methods=["POST"])
def generate_report():
    try:
        data = request.get_json()
        subject, topic, level, branch = data.get("subject",""), data.get("topic",""), data.get("level","SY"), data.get("branch","Computer Engineering")
        college = data.get("college", "")
        system = "You are helping an SPPU engineering student write a professional lab/project report. Follow SPPU submission format exactly."
        prompt = f"""Write a complete SPPU lab/project report:

# 📋 LABORATORY / PROJECT REPORT

## Cover Page
**{college or 'College Name'}**
*Affiliated to Savitribai Phule Pune University (SPPU)*
**Subject:** {subject}
**Experiment/Project:** {topic}
**Branch:** {branch} | **Year:** {level}
**Academic Year:** 2024-25
---

## Certificate
*This is to certify that this report is submitted by _____________ (Roll No: ______)
in partial fulfillment of the requirements for {subject}, {level} {branch}, SPPU.*

*Date: _______ | Staff Signature: _______ | HOD Signature: _______*
---

## Index / Table of Contents

## 1. Aim / Objective
## 2. Theory / Background Knowledge
## 3. Hardware / Software Requirements
## 4. Procedure / Algorithm / Flowchart
## 5. Program Code (with comments)
## 6. Output / Results / Screenshots (described)
## 7. Observations Table
## 8. Conclusion & Learning Outcomes
## 9. FAQ (Viva Questions with Answers — 10 questions)
## 10. References (IEEE Format)

Make it detailed, submission-ready for SPPU {level} {branch}."""
        return jsonify({"result": call_groq(system, prompt)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/generate/doubt", methods=["POST"])
def clear_doubt():
    try:
        data = request.get_json()
        subject, doubt, level, branch = data.get("subject",""), data.get("topic",""), data.get("level","SY"), data.get("branch","Computer Engineering")
        system = f"You are a friendly SPPU {branch} tutor. Level: {level} — {LEVEL_PROMPTS.get(level,'')}. Be patient, clear, use examples."
        prompt = f"""SPPU {level} {branch} student has this doubt in {subject}:
"{doubt}"

Answer format:
## 🎯 Direct Answer
[Answer the doubt immediately and clearly]

## 📖 Concept Explanation
[Explain with a simple example suited to {level} level]

## 🔗 Connect to What You Know
[Link to previously studied concepts]

## ⚠️ Common Misconceptions
[What students usually get wrong about this]

## 🧠 Memory Trick
[A tip, mnemonic, or analogy to remember this]

## 📝 How It Appears in SPPU Exams
[Expected question patterns, marks weightage]

## 💡 Key Takeaway"""
        return jsonify({"result": call_groq(system, prompt)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
