from langgraph.prebuilt import create_react_agent
from langchain_core.tools import tool
from langchain_community.chat_models import ChatLiteLLM
from langchain_openai import ChatOpenAI

# If you swap to openai and set base url it works.
# llm = ChatOpenAI(
#     model="gpt-4o-mini",                    # exact model name you passed to litellm
#     base_url="http://localhost:4000",       # local proxy
# )

llm = ChatLiteLLM(
    model="gpt-4o-mini",                    # exact model name you passed to litellm
    api_base="http://localhost:4000",       # local proxy
    api_key="proxy",                        # any non-empty string (proxy ignores it)
    # temperature=0.7,
    # max_tokens=1000,
)

@tool
def mock_tool(input: str) -> str:
    """this is a mock tool."""
    return "mock_tool_response"

react_agent = create_react_agent(
    model=llm,
    tools=[mock_tool],
    prompt="You are a helpful assistant"
)