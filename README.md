# triage-pipeline


## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/)

## Setup

```bash
uv sync
```

## Usage

```bash
uv run triage-pipeline
```

## Development

```bash
uv run pytest
uv run ruff check .
```

## Layout

```text
src/triage_pipeline/  package source
tests/                test suite
```
