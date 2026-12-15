import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

project = "Matrix"
language = "ru"
extensions = ["sphinx.ext.autodoc"]
autoclass_content = "both"
exclude_patterns = ["_build"]
