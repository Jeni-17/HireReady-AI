# llm_call.py
import os
import json
from dotenv import load_dotenv
import openai
from litellm import completion

# Load .env file
load_dotenv()

# Set API key from .env
openai.api_key = os.getenv("OPENAI_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "mistral/mistral-large-latest")


def get_response_from_llm(prompt):
    """
    Calls the LLM and returns the response.

    Args:
        prompt (str): The string to prompt the LLM with.

    Returns:
        str: The response from the LLM.
    """
    # Using litellm completion (your original logic)
    response = completion(
        model=LLM_MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content


def parse_json_response(response):
    """
    Parses a JSON response string from the LLM.

    Args:
        response (str): The LLM response to parse.

    Returns:
        dict or None: Parsed JSON or None if invalid.
    """
    try:
        response = response.strip("```json").strip("```")
        return json.loads(response)
    except json.JSONDecodeError:
        return None
