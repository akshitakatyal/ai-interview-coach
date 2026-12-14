from model_config import generate_text

def analyze_resume_agent(resume_text):
    prompt = f"""
    You are a Resume Analyzer Agent.

    Analyze the resume professionally.

    Provide:
    - ATS score
    - strengths
    - weaknesses
    - improvement suggestions

    Resume:
    {resume_text}
    """

    return generate_text(prompt)