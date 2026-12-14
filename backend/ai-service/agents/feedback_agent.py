from model_config import generate_text


def feedback_agent(question, answer):

    prompt = f"""
    You are a Feedback Evaluation Agent.

    Interview Question:
    {question}

    Candidate Answer:
    {answer}

    Evaluate:
    - technical accuracy
    - communication
    - missing concepts
    - improvements
    """

    return generate_text(prompt)