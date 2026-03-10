def calculator(content: str):
    """
    Evaluates a mathematical string expression and returns the result.

    Supported operations: +, -, *, /, **, sqrt, sin, cos.
    Args:
        content (str): A string representing a mathematical calculation 
                          (e.g., "2 + 2", "sqrt(16)").

    Returns:
        float: The result of the calculation.
    """
    return eval(content)