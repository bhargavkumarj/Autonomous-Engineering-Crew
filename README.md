# Autonomous Engineering Crew

A team of four AI agents that turns a requirement written in plain English into a working Python app, with a design, backend, UI and unit tests.

## How it works

| Agent | Work |
|---|---|
| Engineering Lead | Writes the design. It has no tools to write files, so it cannot write the code itself. |
| Backend Engineer | Writes the Python backend |
| Frontend Engineer | Builds a Gradio UI and checks that it loads |
| Test Engineer | Writes unit tests, runs them, and fixes the backend until they pass |

The agents run one after another using CrewAI. The lead uses a stronger model because everyone depends on the design, and the other three use a cheaper one.

The code written by the agents runs inside a Docker container, with a limit of 300 seconds for each script. Only the `sandbox/` folder is shared with the container, and the file tools cannot read or write outside that folder.

**Tech used:** Python, CrewAI, OpenAI API, MCP (Context7), Docker, Gradio

## How to run

You need Python 3.12 or 3.13, `uv`, an OpenAI API key, and Docker running.

```bash
cp .env.example .env                  # add your OPENAI_API_KEY
uv sync
uv run engineering-crew doctor        # checks Docker, uv and the API key
uv run engineering-crew run           # builds the default project
```

Open the app that the agents built:

```bash
cd sandbox && uv run app.py
```

There are three sample requirements: `trading`, `library` and `scheduler`. You can also give your own.

```bash
uv run engineering-crew run --requirement library
uv run engineering-crew run --file my_spec.txt
```

The `sandbox/` folder is cleared at the start of every run, so copy anything you want to keep.

## Tests

```bash
uv run --extra dev pytest
```

37 tests cover the agent and task config, the sample requirements and the sandbox path checks. They don't need Docker or an API key.

## Limitations

- The result is not always correct. It works best when the requirement has clear rules.
- The container still has network access, so it protects from mistakes and not from harmful code.

More details on the design are in [ARCHITECTURE.md](ARCHITECTURE.md).
