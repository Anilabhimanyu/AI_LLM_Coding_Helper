def explain_code_prompt(code: str, language: str = "python") -> str:
    return f"""
    You are an expert {language} programmer and teacher.
    Explain the following code snippet line-by-line, mention purpose, pitfalls, and a one-paragraph summary.
    Provide an example of improved/idiomatic version if applicable.
    
    Code:
    """
def refactor_prompt(code: str, goal: str = "make it more idiomatic and add type hints") -> str:
    return f"""
    You are a senior developer. Refactor the following code to {goal}.
    Return only the refactored code inside a single fenced code block with language label.
    Do not include extra commentary.
    Code:
    """
