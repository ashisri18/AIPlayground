from src.planner import call_ollama
from src.executor import execute_plan

async def run_agent(task: str):
    prompt = f"""
    You are a QA automation agent.
    Task: {task}.
    Respond in JSON with a 'steps' array.
    Each step has:
      - action: (api_request | ui_navigation)
      - url: target URL
      - data: (for POST if needed)
    Example:
    {{
      "steps": [
        {{"action": "api_request", "url": "...", "data": {{}} }},
        {{"action": "ui_navigation", "url": "..." }}
      ]
    }}
    """
    plan = await call_ollama(prompt)
    print("Agent Plan:", plan)
    await execute_plan(plan)
