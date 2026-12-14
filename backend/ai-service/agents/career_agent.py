from model_config import generate_text


def career_agent(
        resume_context,
        target_role
):

    prompt = f"""
    You are a Career Advisor Agent.

    Resume Context:
    {resume_context}

    Target Role:
    {target_role}

    Suggest:
    - missing skills
    - learning roadmap
    - certifications
    - project ideas
    - career improvements
    """

    return generate_text(prompt)