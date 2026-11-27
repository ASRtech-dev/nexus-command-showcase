# ==============================================================================
# Nexus Command — Public Code Sample: CI AST Architectural Guard
# Author: Alejandro Sanchez Ramirez (All Rights Reserved)
# Purpose: Demonstrates how CI enforces that NO module in the entire backend
#          can import Google GenAI SDK directly outside the Local PII Firewall.
# ==============================================================================
from __future__ import annotations

import ast
from pathlib import Path


def test_no_direct_genai_imports_outside_firewall() -> None:
    """AST architectural guard: ONLY app/infrastructure/llm/gemini_client.py may import google.genai."""
    app_root = Path(__file__).resolve().parents[1] / "app"
    allowed_file = (app_root / "infrastructure" / "llm" / "gemini_client.py").resolve()
    violations: list[str] = []

    for py_file in app_root.rglob("*.py"):
        tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if "google.generativeai" in alias.name:
                        violations.append(f"{py_file}: deprecated import {alias.name}")
                    if "google.genai" in alias.name and py_file.resolve() != allowed_file:
                        violations.append(f"{py_file}: direct import {alias.name}")
            elif isinstance(node, ast.ImportFrom):
                mod = node.module or ""
                names = [a.name for a in node.names]
                if "google.generativeai" in mod or (mod == "google" and "generativeai" in names):
                    violations.append(f"{py_file}: deprecated from-import {mod}")
                is_genai = "google.genai" in mod or (mod == "google" and "genai" in names)
                if is_genai and py_file.resolve() != allowed_file:
                    violations.append(f"{py_file}: direct from-import {mod}")

    assert violations == []
