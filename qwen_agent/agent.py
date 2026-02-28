import httpx
from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm


def fetch_url(url: str) -> dict:
    """Fetch a URL and return its status code and body text.

    Args:
        url: The URL to fetch.

    Returns:
        A dict with 'status_code' and 'body' (truncated to 5000 chars).
    """
    response = httpx.get(url, follow_redirects=True, timeout=15)
    return {
        "status_code": response.status_code,
        "body": response.text[:5000],
    }


root_agent = LlmAgent(
    model=LiteLlm(
        model="openai/mlx-community/Qwen2.5-14B-Instruct-8bit",
        api_base="http://localhost:8080/v1",
        api_key="no-key",
    ),
    name="qwen_agent",
    instruction="You are a helpful assistant powered by Qwen2.5. You can fetch websites using the fetch_url tool.",
    tools=[fetch_url],
)
