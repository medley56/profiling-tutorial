FROM python:3.13-alpine

WORKDIR /app

COPY profiling_tutorial/ /app/profiling_tutorial/
COPY tests/ /app/tests/
COPY pyproject.toml /app/
COPY README.md /app/

RUN pip install --upgrade pip && pip install ".[test]"

ENTRYPOINT [ "pytest", "tests" ]
