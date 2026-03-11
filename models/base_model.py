from pydantic import BaseModel
from typing import Literal

from abc import abstractmethod, ABC

class BaseMessage(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str

class ChatResult(BaseModel):
    message: BaseMessage

class BaseChatModel(BaseModel, ABC):
    model_name: str
    system_instruction: str | None = None
    temperature: float = 1
    max_tokens: int = 100
    top_p: float | None = None
    top_k: float | None = None
    
    # depth: int = 5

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