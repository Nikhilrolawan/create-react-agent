import requests
from models.base_model import BaseChatModel, BaseMessage, ChatResult

class GeminiLLM(BaseChatModel):
    api_key: str
    base_url: str = "https://generativelanguage.googleapis.com/v1beta/interactions"

    def _generate(self, message: list[BaseMessage]) -> ChatResult:
        payload = {
            "model":  self.model_name,
            "input": [m.model_dump() for m in message[-self.depth:]],
            "generation_config": {
            "temperature": self.temperature,
            "max_output_tokens": self.max_tokens,
            "thinking_level": self.thinking_level
            },
        }
        headers = {
            "Content-Type": "application/json",
            "x-goog-api-key": self.api_key
        }
        response = requests.post(url = self.base_url, json = payload, headers = headers)
        response.raise_for_status()
        response = response.json()
        return ChatResult(
            message = BaseMessage(
                role = "assistant",
                content=response["outputs"][1].get("text", "text field not found"),
            ),
            usage= response.get("usage")
        )



