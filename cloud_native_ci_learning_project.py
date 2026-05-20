"""
cloud_native_ci_learning_project.py

一个单文件学习项目：用于理解 CI（持续集成）中的“代码检查、测试、构建、运行”。

运行方式：
  python cloud_native_ci_learning_project.py

运行测试：
  python cloud_native_ci_learning_project.py test

项目目标：
  1. 理解一个最小业务程序如何被自动测试。
  2. 理解 CI 为什么需要“可重复执行”的命令。
  3. 后续可以把下面两个命令放进 CI 流水线：
       python cloud_native_ci_learning_project.py test
       python cloud_native_ci_learning_project.py
"""

from dataclasses import dataclass
from typing import List
import sys


@dataclass
class Task:
    """一个简单的任务对象。"""
    id: int
    title: str
    done: bool = False


class TaskService:
    """
    一个极简任务服务。

    它模拟真实后端服务中的业务逻辑：
    - 创建任务
    - 完成任务
    - 查询任务
    """

    def __init__(self) -> None:
        self._tasks: List[Task] = []
        self._next_id = 1

    def create_task(self, title: str) -> Task:
        if not title or not title.strip():
            raise ValueError("任务标题不能为空")

        task = Task(id=self._next_id, title=title.strip())
        self._tasks.append(task)
        self._next_id += 1
        return task

    def complete_task(self, task_id: int) -> Task:
        for task in self._tasks:
            if task.id == task_id:
                task.done = True
                return task
        raise ValueError(f"任务不存在: {task_id}")

    def list_tasks(self) -> List[Task]:
        return list(self._tasks)

    def completion_rate(self) -> float:
        if not self._tasks:
            return 0.0

        completed = sum(1 for task in self._tasks if task.done)
        return completed / len(self._tasks)


def run_demo() -> None:
    """
    程序入口。

    在真实 CI 中，这相当于验证程序能否正常启动和执行。
    """
    service = TaskService()

    service.create_task("学习 Git")
    service.create_task("学习 CI")
    service.create_task("学习 Docker")
    service.complete_task(2)

    print("当前任务列表：")
    for task in service.list_tasks():
        status = "已完成" if task.done else "未完成"
        print(f"- [{status}] #{task.id} {task.title}")

    print(f"\n完成率：{service.completion_rate():.0%}")


def run_tests() -> None:
    """
    一个不依赖 pytest 的极简测试函数。

    这样设计的目的：
    - 文件只有一个
    - 不需要安装第三方依赖
    - 适合初学者理解 CI 的测试阶段
    """
    service = TaskService()

    # 测试 1：创建任务
    task = service.create_task("学习持续集成")
    assert task.id == 1
    assert task.title == "学习持续集成"
    assert task.done is False

    # 测试 2：标题自动去除空格
    task2 = service.create_task("  学习云原生  ")
    assert task2.title == "学习云原生"

    # 测试 3：空标题不允许创建
    try:
        service.create_task("   ")
        raise AssertionError("空标题应该抛出异常")
    except ValueError:
        pass

    # 测试 4：完成任务
    completed_task = service.complete_task(1)
    assert completed_task.done is True

    # 测试 5：完成率
    assert service.completion_rate() == 0.5

    # 测试 6：不存在的任务不能完成
    try:
        service.complete_task(999)
        raise AssertionError("不存在的任务应该抛出异常")
    except ValueError:
        pass

    print("所有测试通过。")


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        run_tests()
    else:
        run_demo()


if __name__ == "__main__":
    main()
