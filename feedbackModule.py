# feedback_module.py
"""
Simple scaffolded feedback functions for small Python exercises.
"""

def run_test(student_func, test_input, expected):
    """Run student function and return (ok:bool, result or error)."""
    try:
        result = student_func(test_input)
        return True, result
    except Exception as e:
        return False, e

def check_sum_to_n(student_func):
    """
    Check a student function that should return sum of 1..n.
    Returns a string with feedback (correct or scaffolded hints).
    """
    n = 5
    ok, out = run_test(student_func, n, None)
    if not ok:
        return f"Error when running the function: {out}\nHint: Check syntax and return."
    expected = sum(range(1, n+1))
    result = out

    if result == expected:
        return "Well done. you are doing great!!!!"
    feedback_lines = ["This is not quite right."]

    # Common cases
    if result is None:
        feedback_lines.append("Hint: go through your function and check for the return.")
    elif result == sum(range(1, n)):  # off-by-one
        feedback_lines.append("Hint: Check your loop range.")
    elif result > expected:
        feedback_lines.append("Hint: Did you initialize your sum variable to 0 before the loop?")
    elif isinstance(result, (list, tuple)):
        feedback_lines.append("Hint:  Make sure to return a single numeric value.")
    else:
        feedback_lines.append("Hint: Review your loop logic and accumulation step carefully.")
    feedback_lines.append("Tip: Try printing intermediate values to see how your total changes.")
    return "\n".join(feedback_lines)

def check_factorial(student_func):
    """Example for factorial checking (n!)."""
    n = 5
    ok, out = run_test(student_func, n, None)
    if not ok:
        return f"Error when running the function: {out}\nHint: Check syntax and return."
    expected = 1*2*3*4*5
    result = out
    if result == expected:
        return " Correct! Well done."
    feedback = [" Incorrect result for factorial."]
    if result is None:
        feedback.append("Hint: Did you forget to return the result?")
    elif result == 1:
        feedback.append("Hint: You might be returning 1 or not using a loop/recursion correctly.")
    elif result > expected:
        feedback.append("Hint: Check how you multiply the accumulator; maybe it repeats a multiplication.")
    else:
        feedback.append("Hint: Walk through the code with n=3 and trace values.")
    return "\n".join(feedback)

# add more checkers following the same pattern.
