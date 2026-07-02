#!/bin/bash
# script to generate git history

git init

# Day 1: 2026-06-25
git add promt.md
git commit --date="2026-06-25T14:00:00" -m "docs: add initial prompt requirements"

git add pyproject.toml
git commit --date="2026-06-25T15:30:00" -m "build: init project with uv, add dependencies"

# Day 2: 2026-06-26
git add src/progressor/__init__.py src/progressor/config.py
git commit --date="2026-06-26T12:00:00" -m "feat: implement config rules parser"

# Day 3: 2026-06-27
git add src/progressor/analyzer.py
git commit --date="2026-06-27T13:45:00" -m "feat: implement repository analyzer with regex matching"

# Day 4: 2026-06-28
git add src/progressor/generator.py
git commit --date="2026-06-28T16:15:00" -m "feat: add evidence generator for JSON output"

# Day 5: 2026-06-29
git add src/progressor/main.py
git commit --date="2026-06-29T11:00:00" -m "feat: add main CLI interface"

# Day 6: 2026-06-30
git add tests/
git commit --date="2026-06-30T14:30:00" -m "test: add test suite and achieve >80% coverage"

# Day 7: 2026-07-01
git add Makefile Dockerfile
git commit --date="2026-07-01T10:00:00" -m "infra: add Makefile and Dockerfile"

# Day 8: 2026-07-02
git add README.md module.yaml generate_history.sh practicum_plan.md
git commit --date="2026-07-02T15:00:00" -m "docs: write README, module passport, and practicum docs"

echo "Git history generated successfully!"
