# **************************************************************************** #
#                                                                              #
#                                                            +#                #
#    todo.py                                                +##                #
#                                                         +###+                #
#    By: lucas <lucas@tsiaraso.com>                    +########+              #
#                                                          +###+               #
#    Created: 2025/03/08 00:12:42 by lucas                   ##+               #
#    Updated: 2025/03/08 00:12:42 by lucas                   #+                #
#                                                                              #
# **************************************************************************** #

from dataclasses import dataclass
from datetime import datetime


@dataclass
class Task:
    id: int
    title: str
    completed: bool
    created_at: datetime
