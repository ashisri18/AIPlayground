from langchain.llms import Ollama

class GherkinGenerator:
    def __init__(self, model_name="llama3"):
        self.llm = Ollama(model=model_name)

    def generate_feature(self, acceptance_criteria: str) -> str:
        prompt = f"""
        Convert the following acceptance criteria into a BDD-style Gherkin feature file:

        Acceptance Criteria:
        {acceptance_criteria}

        Output only the .feature file content.
        """
        return self.llm.invoke(prompt)
