import json
import os
from functools import lru_cache
from dotenv import load_dotenv
from fastapi import HTTPException
from openai import OpenAI

load_dotenv()

GROQ_MODEL = "openai/gpt-oss-120b"
LEARNING_RESPONSE_FORMAT = {
    "type": "json_schema",
    "json_schema": {
        "name": "learning_response",
        "strict": True,
        "schema": {
            "type": "object",
            "properties": {
                "ai_answer": {"type": "string"},
                "follow_up_questions": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["ai_answer", "follow_up_questions"],
            "additionalProperties": False,
        },
    },
}


@lru_cache(maxsize=1)
def get_llm_client() -> OpenAI:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise HTTPException(status_code=503, detail="AI chat requires a Groq API key.")
    return OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")


def send_prompt_to_llm(prompt: str) -> dict:
    """
    Sends prompt to Groq LLM
    and returns structured response.
    """
    client = get_llm_client()
    try:
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {"role": "system", "content": "Return a JSON learning response."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.7,
            reasoning_effort="low",
            max_completion_tokens=1536,
            response_format=LEARNING_RESPONSE_FORMAT,
        )
        return json.loads(response.choices[0].message.content or "")
    except json.JSONDecodeError as error:
        raise HTTPException(
            status_code=500,
            detail="Groq did not return a complete learning response.",
        ) from error
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Groq API failed: {str(e)}")
