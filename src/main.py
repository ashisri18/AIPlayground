from src.planner import call_ollama
from src.executor import execute_plan

if __name__ == "__main__":
    user_test = """
    Create a user via API at https://jsonplaceholder.typicode.com/posts
    with { "username": "ashish123", "password": "testpass" }.
    Then go to https://example.com/login,
    login with the same user,
    and verify the page contains 'Welcome'.
    """

    print("🔹 Generating plan with Ollama...")
    plan = call_ollama(user_test)
    print("AI Plan:\n", plan)

    print("\n🔹 Executing plan with Playwright...")
    results = execute_plan(plan)

    print("\nExecution Results:")
    for r in results:
        print(r)
