"""Simple in-memory task manager."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional


@dataclass
class Task:
    id: int
    title: str
    done: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    priority: int = 1  # 1 = low, 2 = medium, 3 = high


class TaskManager:
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add(self, title: str, priority: int = 1) -> Task:
        task = Task(id=self._next_id, title=title, priority=priority)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def complete(self, task_id: int) -> Optional[Task]:
        task = self._get_by_id(task_id)
        if task:
            task.done = True
        return task

    def delete(self, task_id: int) -> bool:
        task = self._get_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False

    def filter_by_status(self, done: bool) -> List[Task]:
        """Return tasks that match the given completion status."""
        return [t for t in self._tasks if t.done == done]

    def filter_by_priority(self, priority: int) -> List[Task]:
        """Return tasks matching the given priority level (1, 2, or 3)."""
        return [t for t in self._tasks if t.priority == priority]

    def sort_by_priority(self) -> List[Task]:
        """Return all tasks sorted descending by priority (highest first)."""
        return sorted(self._tasks, key=lambda t: t.priority, reverse=True)

    def summary(self) -> dict:
        """Return a dict with total, done, and pending counts."""
        done = sum(1 for t in self._tasks if t.done)
        return {"total": len(self._tasks), "done": done, "pending": len(self._tasks) - done}

    def _get_by_id(self, task_id: int) -> Optional[Task]:
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def all(self) -> List[Task]:
        return list(self._tasks)
