def build_test_case_prompt(user_story):
    return f"""
            You are a QA expert.

            Generate test cases for the following requirement:

            {user_story}

            Include:
            - Positive test cases
            - Negative test cases
            - Edge cases
            - Security cases
            - Test data
            """