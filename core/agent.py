from groq import Groq
from .config import Config

class NovaAgent:
    def __init__(self):
        Config.validate()
        # Initialize Groq client
        self.client = Groq(api_key=Config.API_KEY)
        self.model = Config.MODEL

    def generate_command(self, user_input: str, os_type: str) -> str:
        """
        Translates natural language to a system command using Groq (Llama 3.1).
        """
        system_prompt = (
            f"You are a professional system administrator expert in {os_type}. "
            "Your goal is to convert natural language requests into the most efficient "
            "and safe shell command. "
            "CRITICAL RULES:\n"
            "1. Return ONLY the command itself. No explanations, no markdown code blocks, no commentary.\n"
            "2. If the request is malicious or dangerous, return 'ERROR: Dangerous request'.\n"
            "3. Use the most compatible flags for the given OS.\n"
            "4. If you cannot fulfill the request, return 'ERROR: Unable to translate'."
        )

        # Groq uses the same chat completion format as OpenAI
        chat_completion = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ],
            temperature=0
        )

        return chat_completion.choices[0].message.content.strip()
