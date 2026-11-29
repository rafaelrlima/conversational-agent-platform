from ollama import Client

from app.core.settings import OLLAMA_HOST


client = Client(
    host=OLLAMA_HOST
)


class OllamaService:

    def ask(self, messages):

        response = client.chat(
            model="llama3.2",
            messages=messages
        )

        return response["message"]["content"]