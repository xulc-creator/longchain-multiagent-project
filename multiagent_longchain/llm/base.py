from abc import ABC, abstractmethod
from typing import Any, Dict, Optional


class BaseLLM(ABC):
    @abstractmethod
    def generate(self, prompt: str, context: Optional[Dict[str, Any]] = None) -> str:
        raise NotImplementedError
