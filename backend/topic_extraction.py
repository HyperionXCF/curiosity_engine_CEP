from fastapi import HTTPException
from llm_service import GROQ_MODEL, get_llm_client


def send_plain_prompt_to_llm(prompt: str) -> str:
    """
    Sends prompt to LLM and returns plain text response.
    Used for simple tasks like topic extraction.
    """
    client = get_llm_client()
    try:
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {"role": "system", "content": "You are a precise AI assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
            reasoning_effort="low",
            max_completion_tokens=256,
        )

        return (response.choices[0].message.content or "").strip()

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Groq API failed: {str(e)}"
        )


def extract_topic_from_user_input(user_input: str) -> str:
    prompt = f"""
User asked: "{user_input}"

Extract a short topic name (1-3 words).
Return ONLY the topic name.
Do not explain.
"""

    try:
        topic = send_plain_prompt_to_llm(prompt)

        if not topic:
            return "General"

        return topic.strip()

    except Exception as e:
        print(f"Error extracting topic: {e}")
        return "General"
