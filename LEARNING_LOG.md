\# Learning log



\- 2026-12-15 S1 (part): repo, venv, Ollama qwen2.5:7b, hello\_llm.py, PR #1.

\- 2026-12-18 S1 done: ruff + pre-commit hook blocks bad commits (tested with unused import); hooks need `pre-commit install` per clone; check `git status` before `git add .`.

\- 2026-12-18 S2 (part): HF ch1, decoder models predict one token at a time from earlier tokens; valid JSON ≠ true content. DisruptionEvent schema: optional = may be None, required = must exist; field named "date" hid the type (renamed event\_date). Next: connect to Ollama, test 5 snippets.

\- 2026-12-29 S2 done: built extract.py to loop over 5 snippets using Ollama qwen2.5:7b and validate each DisruptionEvent with Pydantic. 5 of 5 valid, 2 of 5 types correct. Qwen invented 2023-03-01 for “last week”. Logged errors in ERROR_NOTES.md.
