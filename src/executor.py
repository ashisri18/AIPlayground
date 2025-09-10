import nest_asyncio
from playwright.async_api import async_playwright

# Jupyter already has an event loop, so patch it
nest_asyncio.apply()

async def execute_plan(plan: dict):
    """Execute API + UI actions from the LLM's plan."""
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()

        request_context = await p.request.new_context()

        for step in plan.get("steps", []):
            if step["action"] == "api_request":
                response = await request_context.post(
                    step["url"],
                    data=step.get("data", {})
                )
                print("API Status:", response.status)
                data = await response.json()
                print("API JSON:", data)
                step["api_response"] = data  # Save for chaining

            elif step["action"] == "ui_navigation":
                url = step["url"]
                # Replace placeholder with API result if needed
                if "{{post_id}}" in url:
                    post_id = plan["steps"][0].get("api_response", {}).get("id", 1)
                    url = url.replace("{{post_id}}", str(post_id))

                await page.goto(url)
                print("Title:", await page.title())

        await browser.close()
