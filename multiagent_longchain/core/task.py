from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict
import uuid


class TaskStatus(str, Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"
    BLOCKED = "blocked"


@dataclass
class TaskNode:
    title: str
    objective: str
    expected_output: str
    status: TaskStatus = TaskStatus.TODO
    result: str = ""
    critique: str = ""
    task_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "task_id": self.task_id,
            "title": self.title,
            "objective": self.objective,
            "expected_output": self.expected_output,
            "status": self.status.value,
            "result": self.result,
            "critique": self.critique,
            "metadata": self.metadata,
        }
