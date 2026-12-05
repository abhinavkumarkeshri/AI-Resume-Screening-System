import os
import time
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
import json
from pydantic import BaseModel
#step-1: Load environment variables from .env file , copt env file in day1 folder
load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables. Please set it in the .env file.")
#step-2: Cr eate a Groq client instance
client=Groq(api_key=my_api_key)
model="openai/gpt-oss-120b"

####### pART-1
job_description="""
Description
Do you want to solve real customer problems through innovative technology? Do you enjoy working on scalable services in a collaborative team environment? Do you want to see your code directly impact millions of customers worldwide?

At Amazon, we hire the best minds in technology to innovate and build on behalf of our customers. Customer obsession is part of our company DNA, which has made us one of the world's most beloved brands.

Our Software Development Engineers (SDEs) use modern technology to solve complex problems while seeing their work's impact first-hand. The challenges SDEs solve at Amazon are meaningful and influence millions of customers, sellers, and products globally. We seek individuals passionate about creating new products, features, and services while managing ambiguity in an environment where development cycles are measured in weeks, not years.

At Amazon, we believe in ownership at every level. As an SDE-I, you'll own the entire lifecycle of your code - from design through deployment and ongoing operations. This ownership mindset, combined with our commitment to operational excellence, ensures we deliver the highest quality solutions for our customers.

We're looking for curious minds who think big and want to define tomorrow's technology. At Amazon, you'll grow into the high-impact engineer you know you can be, supported by a culture of learning and mentorship. Every day brings exciting new challenges and opportunities for personal growth.
Key job responsibilities
• Collaborate and communicate effectively with experienced cross-disciplinary Amazonians to design, build, and operate innovative products and services that delight our customers, while participating in technical discussions to drive solutions forward.
• Design and develop scalable solutions using cloud-native architectures and microservices in a large distributed computing environment.
• Participate in code reviews and contribute to technical documentation.
• Build and maintain resilient distributed systems that are scalable, fault-tolerant, and cost-effective.
• Leverage and contribute to the development of GenAI and AI-powered tools to enhance development productivity while staying current with emerging technologies.
• Write clean, maintainable code following best practices and design patterns.
• Work in an agile environment practicing CI/CD principles while participating in operational responsibilities including on-call duties.
• Demonstrate operational excellence through monitoring, troubleshooting, and resolving production issues.
Basic Qualifications
- Experience with at least one general-purpose programming language such as Java, Python, C++, C#, Go, Rust, or TypeScript
- Experience with data structure implementation, basic algorithm development, and/or object-oriented design principles
- Currently has, or is in the process of obtaining a bachelor’s degree in Computer Science, Computer Engineering, Data Science, Information Systems, or related STEM fields
- Must be 18 years of age of older
Preferred Qualifications
- Experience from previous technical internship(s) or demonstrated project experience
- Experience with one or more of the following: AI tools for development productivity, Cloud platforms (preferably AWS), Database systems (SQL and NoSQL), Contributing to open-source projects, Version control systems, Debugging and troubleshooting complex systems
- Demonstrated ability to learn and adapt to new technologies quickly
- Basic understanding of software development lifecycle (SDLC)
- Strong problem-solving and analytical skills
- Excellent written and verbal communication skills
"""
# make class of JoDescrip for making json
class JobD(BaseModel):
    role:str
    required_skills:list[str]
    preferred_skills:list[str]
    min_experience:float | None
    education_requirements:list[str]
    responsibilities:list[str]
jobd_schema=JobD.model_json_schema()
# give system prompt to the model to extract the information from the job description and give the output in json format
system_prompt=f"""
You are an expert HR assistant.

Your job is to analyze job descriptions and extract
structured information from them.

Return ONLY valid JSON matching this schema:{jobd_schema}

IMPORTANT:
Do NOT return the schema itself.
Do NOT return fields like "properties", "title" or "type".
Fill the schema with actual information extracted from the job description.

If minimum experience is not mentioned, return null.
If information for a list is missing, return an empty list.
Do not invent information.
"""
# Now create a user prompt to send to the model with the job description
user_prompt=f"""
Analyze the following job description and extract structured information from it:{job_description}"""
# making message system and message user to send to the model
message_system={"role":"system","content":system_prompt}
message_user={"role":"user","content":user_prompt}
messages=[message_system,message_user]

# making response format to tell the model to give the output in json format
response_format={"type":"json_object"}

#send the prompt to the LLM and get the response
response=client.chat.completions.create(model=model,messages=messages,response_format=response_format)
answer=response.choices[0].message.content
### convert raw json answer into readable form
job_data=json.loads(answer)
job=JobD(**job_data) # convert json into pydantic model
print(job.min_experience)
print(job.education_requirements)

##### Pat-2 (Defining Resume SChema)
class Experience(BaseModel):
    company:str | None=None
    role:str | None=None
    duration:str | None=None
    description:str | None
    skills_used:list[str] =[] # initializing empty list so that it can be filled with skills used in the experience

class Resume(BaseModel):
    name:str 
    email:str | None=None
    phone:str | None=None
    
    total_experience:str | None=None
    skills: list[str] =[] # initializing empty list so that it can be filled with skills used in the resume
    education:list[str] =[] # initializing empty list so that it can be filled with education
    experiences:list[Experience] =[] # initializing empty list so that it can be filled with experiences in the resume
    projects:list[str] =[] # initializing empty list so that it can be filled with projects in the resume
    certifications:list[str] =[] # initializing empty list so that it can be filled with certifications in the resume
    
resume_schema=Resume.model_json_schema()

### PART-3 Resume Reading (changed the code sequence to make it more readable and understandable)
from pypdf import PdfReader
from docx import Document

def read_pdf(file_path):
    reader = PdfReader(file_path)
    text = "" # initialize an empty string to store the extracted text
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n" # add a newline character after each page's text
    return text

def read_docx(file_path):
    doc = Document(file_path)
    text = "" # initialize an empty string to store the extracted text
    # docx mein paragraph hota hai aur har paragraph mein text hota hai. Hum har paragraph ke text ko extract karenge aur ek string mein concatenate karenge.
    for paragraph in doc.paragraphs:
        text += paragraph.text + "\n" # add a newline character after each paragraph's text
    
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells: # cell=column
                text += cell.text + "\n" # add a newline character after each cell's text
    return text

def read_resume(file_path):
    if file_path.suffix.lower() == ".pdf":
        return read_pdf(file_path)
    elif file_path.suffix.lower() == ".docx":
        return read_docx(file_path)
    else:
        return None # if the file is not pdf or docx, return None. We can also raise an exception here but for now we will return None.

##### PART-4 Resume Parsing (Extracting information from the resume's text using LLM)
def parse_resume(resume_text):
    system_prompt =f"""
    You are an expert resume parser.

    Extract information from the resume based on its meaning,
    not only based on exact section headings.

    Different resumes may use different headings.

    For example:
    - Experience
    - Professional Experience
    - Work History
    - Employment
    - Internships

    These may all contain relevant experience.

    Skills may also appear in the skills section,
    work experience, internships or projects.

    Return ONLY valid JSON matching this schema:

    {resume_schema}

    Important rules:

    1. Do not invent information.
    2. If a value is not available, return null.
    3. If a list has no information, return an empty list.
    4. Include internships inside experiences.
    5. Extract skills mentioned across the entire resume.
    """
    user_prompt = f"""
    Parse the following resume and extract structured information from it:
    {resume_text}
    """
    message_system = {"role": "system", "content": system_prompt}
    message_user = {"role": "user", "content": user_prompt}
    messages = [message_system, message_user]
    response_format = {"type": "json_object"}
    response = client.chat.completions.create(model=model, messages=messages, response_format=response_format)
    raw_output = response.choices[0].message.content
    data=json.loads(raw_output)
    resume=Resume(**data)
    return resume

##### PART-5 Resume-JD matching (Comparing the extracted information from the resume with the job description)
# Match resume Model
class MatchResult(BaseModel):
    score: float
    details:dict
    
# Resume and Job Description Matching
def final_score(job, resume):
    match_schema = MatchResult.model_json_schema()
    prompt = f"""
    You are an HR recruiter.

    Compare the candidate's resume with the job description.

    JOB DESCRIPTION:
    {job.model_dump_json(indent=2)}

    CANDIDATE RESUME:
    {resume.model_dump_json(indent=2)}

    Return JSON matching this schema:

    {match_schema}

    Give me:

    1. Candidate name
    2. Matching skills
    3. Missing important skills
    4. Whether experience requirement is met
    5. Overall match percentage from 0 to 100
    6. A short final verdict

    Keep the response concise and easy to read.
    """
    message={"role":"user", "content":prompt}
    messages=[message]
    response_format={"type":"json_object"}
    response=client.chat.completions.create(model=model,messages=messages,response_format=response_format)
    output=response.choices[0].message.content
    data=json.loads(output)
    return MatchResult(**data)
    
##### PART-6 Part 7 – Main Execution (Process All Resumes)
resume_folder = Path("resumes")
all_results = []
for resume_file in resume_folder.iterdir():
    if resume_file.suffix.lower() not in [".pdf", ".docx"]:
        continue
    print(f"Processing resume: {resume_file.name}")
    # Step 1: Read resume
    resume_text = read_resume(resume_file)
    ## Step 2: Parse resume using LLM
    parsed_resume = parse_resume(resume_text)
    time.sleep(5) # given to avoid rate limit error
     # Step 3: Match resume with job description
    result = final_score(job, parsed_resume)
    time.sleep(5) # given to avoid rate limit error for next resume processing
    
    print("Score:", result.score)
    all_results.append({
        "name": parsed_resume.name,
        "score": result.score,
        "details": result.details
    })
    
     # Sort results by score in descending order
# Sort results by score in descending order
all_results.sort(
    key=lambda candidate: candidate["score"],
    reverse=True
)

top_2 = all_results[:2]
worst_2 = all_results[-2:]

print("\nTop 2 Candidates:")

for candidate in top_2:
    print(
        candidate["name"],
        "-",
        candidate["score"],
        "%"
    )
    print(candidate["details"])

print("\nLOWEST 2 CANDIDATES")

for candidate in worst_2:
    print(
        candidate["name"],
        "-",
        candidate["score"],
        "%"
    )
    print(candidate["details"])