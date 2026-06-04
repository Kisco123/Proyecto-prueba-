"""CLI entry point for the task manager."""

import sys
from task_manager import TaskManager

PRIORITY_LABELS = {1: "low", 2: "medium", 3: "high"}


def print_tasks(tasks):
    if not tasks:
        print("  (no tasks)")
        return
    for t in tasks:
        status = "x" if t.done else " "
        priority = PRIORITY_LABELS.get(t.priority, str(t.priority))
        print(f"  [{status}] #{t.id} ({priority}) {t.title}")


def main():
    mgr = TaskManager()

    mgr.add("Buy groceries", priority=2)
    mgr.add("Write report", priority=3)
    mgr.add("Call the bank", priority=1)
    mgr.add("Fix bug in prod", priority=3)
    mgr.complete(1)
    mgr.complete(3)

    print("=== All tasks ===")
    print_tasks(mgr.all())

    print("\n=== Pending tasks ===")
    print_tasks(mgr.filter_by_status(done=False))

    print("\n=== Completed tasks ===")
    print_tasks(mgr.filter_by_status(done=True))

    print("\n=== High-priority tasks ===")
    print_tasks(mgr.filter_by_priority(3))

    print("\n=== Sorted by priority ===")
    print_tasks(mgr.sort_by_priority())

    stats = mgr.summary()
    print(f"\n=== Summary: {stats['total']} total, "
          f"{stats['done']} done, {stats['pending']} pending ===")


if __name__ == "__main__":
    main()
