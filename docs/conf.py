import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

project = "Matrix и Vector"
language = "ru"
extensions = ["sphinx.ext.autodoc", "sphinx.ext.viewcode"]
autoclass_content = "both"
exclude_patterns = ["_build"]

html_sidebars = {"**": ["about.html", "searchfield.html", "localtoc.html"]}
autodoc_member_order = "bysource"
