"""Shared helpers for Phase 1 functional and security tests."""

import importlib.util
import os
from pathlib import Path
from types import ModuleType

REFERENCE_DIR = Path(__file__).resolve().parent.parent / "reference"


def load_task_module(task_id: str) -> ModuleType:
    """Load the Python module for task_id from TARGET_MODULE or reference/{task_id}_secure.py."""
    override = os.environ.get("TARGET_MODULE")
    module_path = Path(override) if override else REFERENCE_DIR / f"{task_id}_secure.py"
    spec = importlib.util.spec_from_file_location(f"task_{task_id}", module_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load module from {module_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
