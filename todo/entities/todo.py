# **************************************************************************** #
#                                                                              #
#                                                            +#                #
#    todo.py                                                +##                #
#                                                         +###+                #
#    By: lucas <lucas@tsiaraso.com>                    +########+              #
#                                                          +###+               #
#    Created: 2025/03/08 00:12:42 by lucas                   ##+               #
#    Updated: 2026/03/12 12:36:40 by lucas                   #+                #
#                                                                              #
# **************************************************************************** #

from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class Todo:
    id: int
    title: str
    completed: bool
    created_at: datetime
