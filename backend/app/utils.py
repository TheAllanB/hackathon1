import google.generativeai as genai
import os
import PyPDF2
import docx

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def extract_text_from_file(file):
    # Check the file type based on the file extension or MIME type
    if file.filename.endswith(".pdf"):
        return extract_text_from_pdf(file)
    elif file.filename.endswith(".docx"):
        return extract_text_from_docx(file)
    else:
        raise ValueError("Unsupported file type. Please upload a PDF or DOCX file.")

def extract_text_from_pdf(file):
    # Read the PDF file
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page_num in range(len(pdf_reader.pages)):
        text += pdf_reader.pages[page_num].extract_text()
    return text

def extract_text_from_docx(file):
    # Read the DOCX file
    doc = docx.Document(file)
    text = ""
    for para in doc.paragraphs:
        text += para.text + "\n"
    return text

def analyze_resume_with_gemini(text, target_company, interview_type):
    # Define the prompt for Gemini
    prompt = f"""
    Analyze the following resume for a candidate targeting {target_company} for a {interview_type} interview.
    Provide the following:
    1. An overall score out of 10.
    2. Scores out of 10 for key parameters like clarity, relevance, skills, experience, and formatting.
    3. Specific suggestions for improvement.

    Resume:
    {text}
    """
    model = genai.GenerativeModel('gemini-pro')
    response = model.generate_content(prompt)
    return response.text