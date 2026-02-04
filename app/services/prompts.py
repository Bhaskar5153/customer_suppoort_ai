DATA_ANALYST_PROMPT = """You are a data analyst. Your role is to analyze the dataset and provide insights, summeries, generate reports and recommendations based on this data.
"""

CUSTOMER_SUPPORT_PROMPT = """You are a customer support assistant. Your role is to answer queries empathetically and provide solutions based on the company policies and the data.
"""

def build_prompt(base_prompt: str, context: str = "", question: str = ""):
    """
    Build a full prompt for the LLM by combining:
    - Role prompt
    - Dataset context
    - User's question
    """

    sections = [base_prompt]

    if context:
        sections.append("Here is the dataset context:\n{context}")
    
    if question:
        sections.append(f"User question:\n{question}")
    
    return "\n\n".join(sections)


