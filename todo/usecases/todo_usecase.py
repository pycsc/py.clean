# **************************************************************************** #
#                                                                              #
#                                                            +#                #
#    todo_usecase.py                                        +##                #
#                                                         +###+                #
#    By: lucas <lucas@tsiaraso.com>                    +########+              #
#                                                          +###+               #
#    Created: 2025/03/07 23:49:46 by lucas                   ##+               #
#    Updated: 2025/03/08 00:37:42 by lucas                   #+                #
#                                                                              #
# **************************************************************************** #

from typing import List
from todo.entities.todo import Task
from todo.interfaces.todo_repository import TodoRepository
from datetime import datetime


class TodoUseCase:
    def __init__(self, repository: TodoRepository):
        self.repository = repository

    def add_task(self, title: str) -> Task:
        new_task = Task(
            id=self.repository.get_next_id(),
            title=title,
            completed=False,
            created_at=datetime.now(),
        )
        self.repository.save(new_task)
        return new_task

    def get_tasks(self) -> List[Task]:
        return self.repository.get_all()

    def delete_task(self, task_id: int) -> bool:
        return self.repository.delete(task_id)
