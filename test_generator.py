"""Core test case generation logic"""

import json
import re
import os
from typing import List, Dict, Optional
from dotenv import load_dotenv
import pandas as pd
from openai import OpenAI
from config import SYSTEM_PROMPT

# Load environment variables from .env file
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_test_cases(user_story: str, model: str = "gpt-4o") -> List[Dict]:
    """Generate test cases using GPT-4o based on user story"""
    
    if not user_story.strip():
        raise ValueError("User story cannot be empty")
    
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Generate test cases for the following user story:\n\n{user_story}"}
            ],
            temperature=0.7,
            max_tokens=3000
        )
        
        response_text = response.choices[0].message.content
        
        # Extract JSON from response
        json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
        if not json_match:
            raise ValueError("Could not extract JSON from response")
        
        json_str = json_match.group(0)
        result = json.loads(json_str)
        
        return result.get("test_cases", [])
    
    except json.JSONDecodeError as e:
        raise ValueError(f"Failed to parse API response: {str(e)}")


def format_as_gherkin(test_case: Dict) -> str:
    """Format test case as Gherkin/BDD"""
    
    preconditions = ", ".join(test_case.get("preconditions", []))
    steps = "\n    And ".join(test_case.get("steps", []))
    
    gherkin = f"""Scenario: {test_case.get('title', 'Test Case')}
    Given {preconditions}
    When {steps}
    Then {test_case.get('expected_result', 'Success')}"""
    
    return gherkin


def format_as_plain_text(test_case: Dict) -> str:
    """Format test case as plain English"""
    
    text = f"""Test Case: {test_case.get('test_case_id', 'N/A')}
Title: {test_case.get('title', 'N/A')}
Type: {test_case.get('type', 'N/A')}
Priority: {test_case.get('priority', 'N/A')}

Description:
{test_case.get('description', 'N/A')}

Preconditions:
{chr(10).join(['• ' + p for p in test_case.get('preconditions', [])])}

Steps:
{chr(10).join([f'{i+1}. {s}' for i, s in enumerate(test_case.get('steps', []))])}

Expected Result:
{test_case.get('expected_result', 'N/A')}
"""
    
    return text


def export_to_csv(test_cases: List[Dict], filename: str = "test_cases.csv") -> str:
    """Export test cases to CSV"""
    
    df = pd.DataFrame(test_cases)
    df.to_csv(filename, index=False)
    return filename


def export_to_excel(test_cases: List[Dict], filename: str = "test_cases.xlsx") -> str:
    """Export test cases to Excel"""
    
    df = pd.DataFrame(test_cases)
    df.to_excel(filename, index=False, sheet_name="Test Cases")
    return filename


def create_dataframe(test_cases: List[Dict]) -> pd.DataFrame:
    """Convert test cases to DataFrame for display"""
    
    data = []
    for tc in test_cases:
        data.append({
            "ID": tc.get("test_case_id", "N/A"),
            "Type": tc.get("type", "N/A").upper(),
            "Title": tc.get("title", "N/A"),
            "Priority": tc.get("priority", "N/A"),
            "Preconditions": " | ".join(tc.get("preconditions", [])),
            "Steps": " → ".join(tc.get("steps", [])),
            "Expected Result": tc.get("expected_result", "N/A"),
        })
    
    return pd.DataFrame(data)
