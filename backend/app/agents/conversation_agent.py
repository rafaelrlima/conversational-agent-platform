from prompts.loader import load_prompt

from app.services.ollama_service import OllamaService


class ConversationAgent:

    def __init__(self):

        self.ollama_service = OllamaService()

        self.sessions = {}

    def _create_session(self):

        return [
            {
                "role": "system",
                "content": load_prompt(
                    "conversational_agent.txt"
                )
            }
        ]

    def chat(
        self,
        session_id: str,
        user_message: str
    ):

        if session_id not in self.sessions:

            self.sessions[session_id] = (
                self._create_session()
            )

        messages = self.sessions[session_id]

        messages.append(
            {
                "role": "user",
                "content": user_message
            }
        )

        MAX_HISTORY = 20

        if len(messages) > MAX_HISTORY:

            messages[:] = (
                [messages[0]]
                + messages[-19:]
            )

        response = self.ollama_service.ask(
            messages
        )

        messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        return response