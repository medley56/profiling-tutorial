"""Example functions"""

import random
import time
# from memory_profiler import profile


PARTICULAR_CACHE: dict[str, "ParticularObject"] = {}


class ParticularObject:
    """Class representing a particular object"""
    def __init__(self, name: str, size: int):
        self.name = name
        self.size = size
        self.data = name.encode("utf-8") * size
        self._init_task_1()
        self._init_task_2()
    
    def __hash__(self):
        """Define hash based on name and size, since data can be large and is a function of name and size"""
        return hash((self.name, self.size))
    
    def __eq__(self, value: object) -> bool:
        """Equality between objects is based on hash"""
        return hash(self) == hash(value)

    def _init_task_1(self):
        """A dummy initialization task that takes 0-100 microseconds"""
        time.sleep(random.random() / 1E4)
    
    def _init_task_2(self):
        """Another dummy initialization task that is very fast"""
        pass


def _get_particular_object(name: str, size: int) -> ParticularObject:
    """Get a particular object (singleton)"""
    key = f"{name}{size}"
    if key in PARTICULAR_CACHE:
        return PARTICULAR_CACHE[key]
    else:
        obj = ParticularObject(name, size)
        PARTICULAR_CACHE[key] = obj
        return obj

# @profile
def generate_particular_objects(n_objects: int, names: list[str], sizes: list[int]) -> list[ParticularObject]:
    """Generate a list of particular objects"""
    objects = []
    for _ in range(n_objects):
        name_idx = random.randint(0, len(names) - 1)
        size_idx = random.randint(0, len(sizes) - 1)
        name = names[name_idx]
        size = sizes[size_idx]
        obj = _get_particular_object(name, size)
        objects.append(obj)
    return objects
