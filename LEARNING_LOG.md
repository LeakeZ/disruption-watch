# Learning log

- 2026-12-15 S1 (part): repo, venv, Ollama qwen2.5:7b, hello_llm.py, PR #1.
- 2026-12-18 S1 done: ruff + pre-commit hook blocks bad commits (tested with unused import); hooks need `pre-commit install` per clone; check `git status` before `git add .`.
- 2026-12-18 S2 (part): HF ch1, decoder models predict one token at a time from earlier tokens; valid JSON ≠ true content. DisruptionEvent schema: optional = has a default, required = must be supplied; field named "date" hid the type (renamed event_date).
- 2026-12-29 S2 done: built extract.py to loop over 5 snippets using Ollama qwen2.5:7b and validate each DisruptionEvent with Pydantic. 5 of 5 valid, 2 of 5 types correct. Qwen invented 2023-03-01 for "last week". Logged errors in ERROR_NOTES.md.
- 2026-12-30 S3 done: I saved 400 Google News RSS articles in SQLite. A UNIQUE constraint on each URL’s SHA-256 hash kept the row count at 400 when I ran ingestion again.