import json
from typing import Any, Dict, List

from multiagent_longchain.core.message import Message


class MemoryStore:
    def __init__(self):
        self.messages: List[Message] = []
        self.events: List[Dict[str, Any]] = []

    def add_message(self, message: Message) -> None:
        self.messages.append(message)

    def add_event(self, event_type: str, payload: Dict[str, Any]) -> None:
        self.events.append({
            "event_type": event_type,
            "payload": payload,
        })

    def search_messages(self, keyword: str) -> List[Message]:
        keyword_lower = keyword.lower()
        return [m for m in self.messages if keyword_lower in m.content.lower()]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "messages": [m.to_dict() for m in self.messages],
            "events": self.events,
        }

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=2)
