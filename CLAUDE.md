# CLAUDE.md

Guidance for Claude when working in this repository.

## Project overview
`test` is a scratch repository used to verify Claude's GitHub access (read, write, branch, push). It contains small example files, not production code.

## Layout
- `hello.py` – prints a greeting and a random number
- `greet.py` – simple greeting function (lives on `claude-test-branch`)
- `src/fibonacci.py` – Fibonacci generator
- `src/test_fibonacci.py` – tests for `fibonacci.py`
- `utils/math_utils.js` – tiny JS helpers
- `NOTES.md`, `README.md` – documentation

## Commands
- Run tests: `cd src && python3 test_fibonacci.py`
- Run the example: `python3 hello.py`

## Conventions
- Python 3.9+, type hints on function signatures, docstrings for public functions.
- Keep files small and self-contained.
- Use clear, imperative commit messages (e.g. "Add fibonacci tests").

## Rules for Claude
- Make changes on a branch and open a PR rather than committing to `main`, unless asked otherwise.
- Do not delete files or rewrite history without explicit confirmation.
- Run the tests before pushing code changes.
- Never commit secrets, tokens or credentials.
