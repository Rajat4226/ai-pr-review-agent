
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm() -> ChatGroq:
    """Create a configured Groq LLM instance."""

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing")

    return ChatGroq(
        api_key=api_key,
        model=os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-120b"
        ),
        temperature=0,
        timeout=30,
        max_retries=2,
    )


if __name__ == "__main__":

    llm = get_llm()

    print("Selected model:", llm.model_name)

    response = llm.invoke(
        "Explain GitHub pull requests in two sentences."
    )

    print(response.content)
