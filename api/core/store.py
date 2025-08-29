from typing import Dict
from api.schemas import Task

class Store:
    def __init__(self):
        self.tasks: Dict[int, Task] = {}
        self._id = 0

    def next_id(self) -> int:
        self._id += 1
        return self._id

STORE = Store()
