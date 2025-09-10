import subprocess
import json

async def call_ollama(prompt: str) -> dict:
    """Call Ollama locally and return structured JSON response."""
    result = subprocess.run(
        ["ollama", "run", "llama3"],
        input=prompt.encode("utf-8"),
        capture_output=True
    )
    raw_output = result.stdout.decode("utf-8").strip()

    # Try parsing JSON from Ollama output
    try:
        return json.loads(raw_output)
    except json.JSONDecodeError:
        return {"action": "error", "details": raw_output}
