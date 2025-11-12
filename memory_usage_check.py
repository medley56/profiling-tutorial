"""Check memory usage script

If this doesn't return output, make sure you've decorated the function to profile with the
@profile decorator from memory_profiler.
"""

from profiling_tutorial.functions import generate_particular_objects


if __name__ == "__main__":
    n_objects = int(1E3)  # Limited number of objects for memory check
    possible_names = [f"object_{i}" for i in range(10)]
    possible_sizes = [10000, 20000, 30000, 40000, 50000]
    generate_particular_objects(n_objects, names=possible_names, sizes=possible_sizes)
