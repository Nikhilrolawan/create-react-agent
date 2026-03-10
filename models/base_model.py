from pydantic import BaseModel
from typing import Literal

from abc import abstractmethod, ABC

class BaseMessage(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str

class ChatResult(BaseModel):
    message: str
    usage: dict | None

class BaseChatModel(BaseModel, ABC):
    model_name: str
    temperature: float = 0.5
    max_tokens: int = 100
    thinking_level: Literal["minimal", "low", "medium", "high"] = "low"
    depth: int = 5

    @abstractmethod
    def _generate(self, message: list[BaseMessage]) -> ChatResult:
        pass

    def invoke(self, input_val: str | list[BaseMessage]) -> BaseMessage:
        """ Handles input conversion to maintain conversation """
        if isinstance(input_val, str):
            message = [BaseMessage(role = "user", content= input_val)]
        else:
            message = input_val
        response = self._generate(message)
        return response.message