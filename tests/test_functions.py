"""Tests for functions.py"""

from profiling_tutorial.functions import generate_particular_objects

N_OBJECTS = int(1E5)


def test_generate_particular_objects():
    """Test creating many particular objects, some of which have the same contents"""
    # 10 possible names and 5 possible sizes
    possible_names = [f"object_{i}" for i in range(10)]
    possible_sizes = [10000, 20000, 30000, 40000, 50000]
    objects = generate_particular_objects(N_OBJECTS, names=possible_names, sizes=possible_sizes)
    assert len(objects) == N_OBJECTS
    obj_set = set(objects)  # Unique objects based on __hash__
    print(f"{len(obj_set)} unique objects created out of {N_OBJECTS} total")
    assert len(obj_set) > 1  # At least some are unique and there is a variety
    assert len(obj_set) < N_OBJECTS  # Some are the same
