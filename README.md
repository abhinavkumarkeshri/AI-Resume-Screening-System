# AI-Powered Resume Screening & Job Description Matching System

An LLM-powered resume screening system that automates resume parsing, job description analysis, candidate evaluation, and candidate ranking using Python, Groq API, and Pydantic.

## 🚀 Overview

Recruiters often receive hundreds of resumes for a single job opening. Manually reviewing each resume and comparing candidates against job requirements can be time-consuming.

This project automates the initial screening process by extracting structured information from job descriptions and resumes, evaluating candidate-job compatibility, and ranking candidates based on their matching scores.

## ✨ Features

- **Job Description Extraction:** Extracts job roles, required skills, preferred skills, educational qualifications, and responsibilities using an LLM.
- **Resume Parsing:** Extracts candidate information, skills, education, work experience, projects, and certifications.
- **Multi-format Support:** Reads resumes in PDF and DOCX formats.
- **Structured Data Extraction:** Uses Pydantic models and JSON schemas to generate structured outputs.
- **Resume-JD Matching:** Compares candidate profiles against job requirements.
- **Candidate Evaluation:** Identifies matching skills, missing skills, and experience requirements.
- **Candidate Ranking:** Sorts candidates based on their overall matching scores and identifies top and lowest-scoring candidates.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Groq API | LLM integration |
| GPT-OSS-120B | Language model |
| Pydantic | Data validation and structured extraction |
| PyPDF | PDF text extraction |
| Python-DOCX | DOCX text extraction |
| JSON | Structured data handling |
| python-dotenv | Environment variable management |

## 🏗️ Project Architecture

The system follows a multi-stage processing pipeline:

**1. Job Description Processing**
- Takes a job description as input.
- Sends the description to the LLM.
- Extracts structured job requirements using Pydantic.

**2. Resume Processing**
- Reads PDF and DOCX resumes.
- Extracts raw text from documents.
- Uses the LLM to identify and extract candidate information.
- Converts extracted information into structured Resume objects.

**3. Resume-JD Matching**
- Compares structured resume data with job requirements.
- Identifies matching and missing skills.
- Evaluates experience requirements.
- Generates an overall matching score and verdict.

**4. Candidate Ranking**
- Stores evaluation results for all candidates.
- Sorts candidates by matching score.
- Displays the top 2 and lowest 2 candidates.

## 📂 Project Structure

```text
AI-Resume-Screening-System/
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── resumes/
    └── (Candidate resumes)
```

**Note:** `.env` and actual candidate resumes should remain local and should not be uploaded to GitHub.

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/abhinavkumarkeshri/AI-Resume-Screening-System.git
```

### 2. Navigate to the project directory

```bash
cd AI-Resume-Screening-System
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from the [Groq Console](https://console.groq.com/keys).

### 6. Add resumes

Place candidate resumes in the `resumes/` directory.

Supported formats:
- PDF
- DOCX

### 7. Run the application

```bash
python resume_parser.py
```

## 📊 Expected Output

The system generates:

- Extracted job description information.
- Structured candidate profiles.
- Matching skills and missing skills.
- Overall candidate matching percentages.
- Candidate evaluation verdicts.
- Top 2 and lowest 2 candidates based on matching scores.

## 🔮 Future Improvements

- Develop an interactive recruiter dashboard.
- Implement a consistent weighted scoring algorithm.
- Integrate a database for candidate management.
- Add duplicate resume detection.
- Generate detailed candidate comparison reports.
- Support additional document formats.

## 👨‍💻 Author

**Abhinav Kumar Keshri**

B.Tech – Information Technology



---

