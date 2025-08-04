Create .env file with openai key and langsmith key

Install dependencies
```bash
uv sync
source .venv/bin/activate
```

Start LiteLLM Proxy:

```bash
export $(cat .env | xargs)
litellm --model gpt-4o-mini
```

litellm proxy should be running on port 4000

Start langgraph server:
```bash
langgraph dev
```