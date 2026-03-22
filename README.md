Udemy training https://www.udemy.com/course/generative-and-agentic-ai-in-production  
22/03/25 Xavier VAN AUSLOOS

## Instant project

### Setup (uv)

This repo uses [uv](https://docs.astral.sh/uv/) for the virtual environment and dependencies.

1. Install uv (see [Installing uv](https://docs.astral.sh/uv/getting-started/installation/)).
2. Create the venv and install the project:

   ```bash
   uv sync
   ```

   This creates `.venv` and installs locked dependencies from `uv.lock`.

3. Set `OPENAI_API_KEY` in your environment (locally: export or a `.env` file; on Vercel: Project → Settings → Environment Variables).

4. Run the API locally with the project environment:

   ```bash
   uv run uvicorn main:app --reload
   ```

   The app entrypoint is `main.py` so Vercel’s Python runtime can discover the FastAPI `app` (see [FastAPI on Vercel](https://vercel.com/docs/frameworks/backend/fastapi)).

### Common commands

| Task | Command |
|------|---------|
| Add a dependency | `uv add <package>` |
| Add a dev-only dependency | `uv add --dev <package>` |
| Recreate venv / sync lockfile | `uv sync` |
| Run a Python file in the venv | `uv run python <file.py>` |

Python version is pinned via `.python-version` (3.12, matching Vercel’s supported runtimes). Change it if you need another interpreter, then run `uv sync` again.
