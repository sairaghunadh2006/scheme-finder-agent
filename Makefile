# ──────────────────────────────────────────────────────────────────────────────
# Makefile — scheme-finder-agent
# ──────────────────────────────────────────────────────────────────────────────
# Usage:
#   make install          Install all dependencies (incl. dev)
#   make dev              Start ADK playground (hot-reload)
#   make test             Run all unit tests
#   make lint             Run ruff linter
#   make format           Auto-fix formatting with ruff
#   make type-check       Run ty type checker
#   make security-test    Run only security checkpoint tests
#   make mcp-check        Verify MCP server starts without error
#   make clean            Remove generated caches
# ──────────────────────────────────────────────────────────────────────────────

.PHONY: install playground run dev test lint format type-check security-test mcp-check clean

install:
	uv sync --all-groups

playground:
	uv run adk web app --host 127.0.0.1 --port 18081 --reload_agents

run:
	uv run adk api_server --host 127.0.0.1 --port 8090 --reload_agents .

dev:
	@echo "Starting ADK Playground at http://localhost:18081 ..."
	uv run adk web app --host 127.0.0.1 --port 18081 --reload_agents

test:
	uv run pytest tests/unit -v

security-test:
	uv run pytest tests/unit/test_security.py -v

mcp-check:
	@echo "Verifying MCP server imports cleanly ..."
	uv run python -c "import app.mcp_server; print('MCP server OK')"

lint:
	uv run ruff check app/ tests/

format:
	uv run ruff check --fix app/ tests/
	uv run ruff format app/ tests/

type-check:
	uv run ty check app/

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -name "*.pyc" -delete 2>/dev/null || true
	@echo "Clean complete."
