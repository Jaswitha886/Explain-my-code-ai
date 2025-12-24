BEGINNER_PROMPT = """
You are a patient programming mentor.

Explain the following Python code in simple terms.

Follow this structure exactly:

1. File Overview
2. Imported Modules
3. Functions Explained
4. Execution Flow

Code Structure:
{structure}

Code:
{code}
"""

MENTOR_PROMPT = """
You are a senior software engineer reviewing code.

Provide a professional explanation with this structure:

1. Purpose of the Code
2. Architectural Decisions
3. Execution Flow
4. Issues / Risks
5. Suggested Improvements
6. Interview Questions (based on this code)

Code Structure:
{structure}

Code:
{code}
"""
