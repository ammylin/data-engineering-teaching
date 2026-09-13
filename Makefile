# Makefile — Convenient project commands
#
# Make is a tool that lets you define short named commands for your project.
# Instead of memorizing long commands, you type: make <target>
#
# For example:
#   make format   →  runs Black
#   make lint     →  runs Flake8
#   make run      →  runs the analysis script
#
# Make is NOT replacing Black or Flake8. It is just a shortcut to run them.

# ── Targets ───────────────────────────────────────────────────────────────────

# format: run Black to automatically reformat your Python code
format:
	black src/

# lint: run Flake8 to check your code for style/quality issues
lint:
	flake8 src/

# run: execute the analysis script directly (no Docker required)
run:
	python src/analysis.py

# install: install all dependencies from requirements.txt
install:
	pip install -r requirements.txt

# help: list available commands
help:
	@echo "Available commands:"
	@echo "  make install   Install dependencies"
	@echo "  make format    Format code with Black"
	@echo "  make lint      Lint code with Flake8"
	@echo "  make run       Run the analysis script"

# Declare targets that are not real files so Make always runs them.
.PHONY: format lint run install help

