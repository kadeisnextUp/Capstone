# Campus Companion server

The FastAPI server that runs C1 to C7 and G1 to G4 (Technical Specification, section 2).

## Setup

Install [uv](https://docs.astral.sh/uv/), then from this folder:

```
uv sync
```

uv installs Python 3.12 if it is missing.

## Settings

Settings are environment variables, checked at startup (G3, D2 2.12). Only two are required:
`SUPABASE_URL` (an https URL) and `SUPABASE_SECRET_KEY`. If any setting is missing or out of
range, the server logs `config_invalid` with the setting's name and exits.

For local runs, put them in `server/.env`, which git ignores. Never commit a key.

```
SUPABASE_URL=https://<project>.supabase.co
SUPABASE_SECRET_KEY=<secret key from the Supabase dashboard>
```

## Run

```
uv run --env-file .env uvicorn app.main:create_app --factory --no-access-log --reload
```

The API description is at http://127.0.0.1:8000/openapi.json, and the /docs page at
http://127.0.0.1:8000/docs. Each request writes one JSON log line (G4, D2 2.13), so uvicorn's
own access log stays off.

## Test and lint

```
uv run pytest
uv run ruff check .
uv run ruff format --check .
```

CI runs the same three commands on every pull request that touches `server/`.
