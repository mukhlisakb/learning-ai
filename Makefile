format: 
	uv run ruff check --fix

	uv run black .

dev:
	uv run uvicorn app.main:app --reload