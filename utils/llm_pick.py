from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

# gpt-6-luna rejects temperature unless reasoning is off.
# Chat Completions structured output also needs reasoning_effort="none".
_LLM_KWARGS = {
    "model": "gpt-6-luna",
    "temperature": 0,
    "reasoning_effort": "none",
}


def pick_llm(level: str):
    """
    Pick the appropriate LLM based on the level of the user question

    Args:
     level: str
        The level of the user question, it can be 'low', 'medium', or 'high'

    Returns:
     ChatOpenAI
        The appropriate ChatOpenAI instance based on the level of the user question
    """
    if level.lower() == 'low':
        llm = ChatOpenAI(**_LLM_KWARGS)
    elif level.lower() == 'medium':
        llm = ChatOpenAI(**_LLM_KWARGS)  # TODO: Change to the appropriate model
    elif level.lower() == 'high':
        llm = ChatOpenAI(**_LLM_KWARGS)  # TODO: Change to the appropriate model
    else:
        raise ValueError(f"Invalid level: {level}")

    return llm
