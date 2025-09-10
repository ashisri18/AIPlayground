from langchain.llms import Ollama

class PlaywrightGenerator:
    def __init__(self, model_name="llama3"):
        self.llm = Ollama(model=model_name)

    def generate_test(self, feature_text: str) -> str:
        prompt = f"""
        Convert the following Gherkin feature into a Playwright test script (JavaScript).
        Use Playwright test runner style.

        Feature:
        {feature_text}

        Output only the Playwright code.
        """
        return self.llm.invoke(prompt)
