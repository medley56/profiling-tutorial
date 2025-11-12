"""Example functions"""

import random


PARTICULAR_CACHE: dict[str, "ParticularObject"] = {}


class ParticularObject:
    """Class representing a particular object"""
    def __init__(self, name: str, size: int):
        self.name = name
        self.size = size
        self.data = "placeholder_data".encode() # Placeholder for data initialization
    
    def __hash__(self):
        """Define hash based on name and size, since data can be large and is a function of name and size"""
        return hash((self.name, self.size))
    
    def __eq__(self, value: object) -> bool:
        """Equality between objects is based on hash"""
        return hash(self) == hash(value)


def generate_particular_objects(n_objects: int, names: list[str], sizes: list[int]) -> list[ParticularObject]:
    """Generate a list of particular objects"""
    objects = []
    for _ in range(n_objects):
        name_idx = random.randint(0, len(names) - 1)
        size_idx = random.randint(0, len(sizes) - 1)
        name = names[name_idx]
        size = sizes[size_idx]
        obj = ParticularObject(name, size)
        objects.append(obj)
    return objects
