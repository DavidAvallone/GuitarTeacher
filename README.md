# Guitar Teacher

Guitar Teacher is organized as a multi-application workspace with a desktop client, web client, backend API, and reusable Python packages.

## Repository layout

- `apps/desktop` — desktop application and tests
- `apps/web` — web application
- `backend` — API routes, dependencies, and services
- `packages` — guitar-domain, vision, audio, teaching, and tablature modules
- `data` — sample assets and test recordings
- `tests` — shared unit, integration, and fixture directories
- `docs` — architecture, data dictionary, and development roadmap

The repository currently provides the project scaffold; feature implementations have not yet been added.

## Python environment

The Python application targets Python 3.12. With `uv` installed, run these commands from the repository root in PowerShell:

```powershell
uv python install 3.12
$env:UV_PROJECT_ENVIRONMENT = "guitar"
uv sync --python 3.12
.\guitar\Scripts\Activate.ps1
```

Python dependencies are declared in `pyproject.toml` and pinned in `uv.lock`. Web dependencies are declared separately in `apps/web/package.json`.
