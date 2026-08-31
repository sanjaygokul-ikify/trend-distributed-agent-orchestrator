from dataclasses import dataclass
from typing import Any, List, Dict, Optional


@dataclass
class Agent:
    id: str
    capabilities: List[str]
    model: Optional['MLModel'] = None

    def can_execute(self, task: 'Task') -> bool:
        return task.requirements in self.capabilities

    def assign_task(self, task: 'Task'):
        task.agent_id = self.id

    def execute_task(self, task: 'Task'):
        if self.model is not None:
            task.result = self.model.predict(task.input_data)
            task.status = "completed"

    def get_knowledge(self) -> Dict:
        return {}

    def get_task_status(self, task: 'Task') -> str:
        return task.status


@dataclass
class Task:
    id: str
    requirements: str
    input_data: Any = None
    agent_id: str = None
    status: str = "pending"
    result: Any = None


@dataclass
class KnowledgeGraph:
    def update(self, knowledge: Dict):
        pass