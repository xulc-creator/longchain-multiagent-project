from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

from multiagent_longchain.core.memory import MemoryStore
from multiagent_longchain.core.message import Message
from multiagent_longchain.llm.base import BaseLLM


class BaseAgent(ABC):
    def __init__(self, name: str, llm: BaseLLM, memory: MemoryStore):
        self.name = name
        self.llm = llm
        self.memory = memory

    def send(self, receiver: str, content: str, metadata: Optional[Dict[str, Any]] = None) -> Message:
        msg = Message(
            sender=self.name,
            receiver=receiver,
            content=content,
            metadata=metadata or {},
        )
        self.memory.add_message(msg)
        return msg

    @abstractmethod
    def run(self, *args, **kwargs):
        raise NotImplementedError
