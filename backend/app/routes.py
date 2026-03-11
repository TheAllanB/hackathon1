from flask import request, jsonify
from app import app
from app.utils import extract_text_from_file, analyze_resume_with_gemini

@app.route("/analyze-resume", methods=["POST"])
def analyze_resume():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    target_company = request.form.get("targetCompany")
    interview_type = request.form.get("interviewType")

    try:
        # Extract text from the file
        text = extract_text_from_file(file)

        # Analyze text using Gemini API
        analysis = analyze_resume_with_gemini(text, target_company, interview_type)

        return jsonify({"analysis": analysis})
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        return jsonify({"error": "An error occurred while processing the file"}), 500