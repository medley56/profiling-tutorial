# Python Profiling Tutorial

## Background

This tutorial will take you through the basics of profiling both CPU time and memory usage using the `pytest-profiling` plugin (for time)
and the `memory-profiler` package (for line by line memory profiling).

*These tools are not the only tools available, but they are easy to use and cover most use cases.*

## Setup

Check out the `baseline` tag in the repo and install packages:

Poetry
```shell
poetry lock && poetry install
```

Pip
```shell
pip install -e ".[test]"
```

## Tutorial Steps

### 0. Get a Baseline

Ensure you have the `baseline` tag checked out.

We're implementing some code that creates `ParticularObject`s when necessary. These objects have a `name`, a `size`, and contain `data`.
The data is the `name` repeated `size` times so the `data` is uniquely associated with a (name, size) pair will always be the same.

The internals of the `ParticularObject`s initialization haven't been implemented yet so it's very fast.

Run the tests to get an idea of how long things take with artificially limited memory (suppose our prod environment is limited).

```shell
cat Dockerfile
docker build -t profiling:latest .
docker run --rm -it -m 100m profiling:latest  # 100MB memory
echo $?  # Get the exit code. 137 means OOM. 0 means all is well.
```

**Take note of how long the test took to run.**

### 1. Noticing the Problem

Check out `problem` tag. In this commit we have implemented code that actually initializes our `ParticularObject` correctly and that initialization takes a few microseconds. 
Run the tests again in exactly the same way (limit the memory) and examine the exit code.

**Hmm... what's the problem here?**

Run the same test locally (not in Docker) and see if it passes.

### 2. Profile Memory Usage Locally

The tests failed with an OOM error and the Docker process was killed as a result. That's weird. 
Let's profile the memory usage in on environment with plenty of memory, like our laptops.

Uncomment the import for `profile` and the `@profile` decorator in `functions.py` to allow the
memory profiler to profile the function.

Examine the `memory_usage_check.py` script. This is our memory profiling test script that calls
the relevant function to check where memory is being used.

On your laptop (not in Docker), run:

```shell
cat memory_usage_check.py
python -m memory_profiler memory_usage_check.py
```

**Which calls are adding memory?**

But wait. There's another problem! How long did those tests take to run?! 
**Compare how long testing took before we implemented these changes.**

### 3. Profile CPU Time

The tests are taking way longer than expected. Let's take a look at where all that time is being spent.

On your laptop (not in Docker), run:

```shell
pytest --profile tests
```

Note that you now have a `prof` directory in your repo (should be ignored by git). This directory contains time profiling results.

Use `snakeviz` to visualize the profiling results (though the text output may be sufficient to identify the problem in some cases).

```
snakeviz prof
```

**Where is the time being spent?**

### 4. The Fix

We have two problems: memory is being wasted on `ParticularObject` instances and their associated data and time is being wasted by creating them.

**Think about how you might solve this problem. What pattern avoids unnecessary object creation when there are many duplicate objects being instantiated?**

Now check out the tag `fix` and run `git diff problem` to see the changes (or use your favorite git GUI program).

Re run the tests with limited memory in Docker and verify the solution worked.

## Gotchas/Tips

- Notice that to do memory profiling, we had to create a separate profiling script that decorated the relevant function with `@profile`. Don't leave this in your code!
- The memory profiler can get confused if you are allocating a lot of memory. If you see negative values coming out of the profiler, change your profiling test case to do less.
- Never profile for both memory and time at the same time! Memory profiling creates overhead that will throw off your time profiling.
- When profiling, make sure you know exactly what you're running. If you run a bunch of tests at once, you may not get a useful result.
- In order to memory profile, you need to be able to run on a system with enough memory. If you're running out of memory everywhere, you likely can't get a profile result before the process is killed. Sometimes you can skip problematic code or reduce your test case to get around this.
- You probably noticed that most of the call stack for a test is in setting up testing frameworks. This is why the navigable SnakeViz GUI is nice. You can drill down to what matters.
