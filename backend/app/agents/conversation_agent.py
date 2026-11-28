from prompts.loader import load_prompt

from app.services.ollama_service import OllamaService


import logging

logging.basicConfig(
    level=logging.INFO
)

class ConversationAgent:

    def __init__(self):

        self.ollama_service = OllamaService()

        from app.memory.in_memory_provider import (
            InMemoryProvider
        )

        self.memory_provider = (
            InMemoryProvider()
        )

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

        if session_id not in self.memory_provider.sessions:

            self.memory_provider.sessions[session_id] = (
                self._create_session()
            )

        messages = self.memory_provider.sessions[session_id]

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

        logging.info(
            f"Session={session_id} "
            f"QuestionLength={len(user_message)} "
            f"ResponseLength={len(response)}"
        )

        messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        return response