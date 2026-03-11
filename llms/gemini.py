from models.base_model import BaseChatModel, BaseMessage, ChatResult
from pydantic import PrivateAttr, model_validator
try:
    from google import genai
    from google.genai import types
    from google.genai.types import GenerateContentConfig
except ImportError:
    raise ImportError("The 'google-genai' library is required. Please install it using 'pip install google-genai'.")

class GeminiLLM(BaseChatModel):
    api_key: str
    base_url: str | None = None
    _client: genai.Client = PrivateAttr()
    _config: GenerateContentConfig = PrivateAttr()

    @model_validator(mode = "after")
    def init_client(self):
        self._client = genai.Client(api_key=self.api_key)
        self._config = GenerateContentConfig(
            temperature=self.temperature,
            top_k = self.top_k,
            top_p = self.top_p,
            max_output_tokens = self.max_tokens,
            system_instruction = self.system_instruction,
        )
        return self

    def _generate(self, messages: list[BaseMessage]) -> ChatResult:
        contents = [{"role": m.role, "parts": [{"text": m.content}]} for m in messages]
        response = self._client.models.generate_content(
                model=self.model_name,
                config=self._config,
                contents=contents, 
        )

        return ChatResult(
            message=BaseMessage(
                role="assistant",
                content=response.text
            ),
            usage=response.usage_metadata
        )