"""Shared helpers for building the session notebooks from a cell list.

Each session module defines a `CELLS` list and calls `build_pair()`. Exercise
cells carry a `solution`: the participant build shows only the stub, the
instructor build shows the worked answer.
"""

import os

import nbformat as nbf

NB_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "notebooks")

# Sentinel used to mark where a participant stub should go inside an exercise.
STUB = "# ---8<--- write your solution below\n"


def md(text):
    return {"type": "md", "source": text.strip("\n")}


def code(source):
    return {"type": "code", "source": source.strip("\n"), "solution": False}


def exercise(prompt_stub, solution):
    """A participant exercise: `prompt_stub` shows in both notebooks,
    `solution` only shows in the instructor build."""
    return {
        "type": "code",
        "source": prompt_stub.strip("\n"),
        "solution": solution.strip("\n"),
    }


def build(cells_spec, name, instructor):
    nb = nbf.v4.new_notebook()
    cells = []
    for c in cells_spec:
        if c["type"] == "md":
            cells.append(nbf.v4.new_markdown_cell(c["source"]))
        else:
            is_exercise = bool(c.get("solution"))
            src = c["solution"] if (is_exercise and instructor) else c["source"]
            cells.append(nbf.v4.new_code_cell(src))
    nb["cells"] = cells
    nb["metadata"] = {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3",
        },
        "language_info": {"name": "python"},
    }
    os.makedirs(NB_DIR, exist_ok=True)
    path = os.path.join(NB_DIR, f"{name}.ipynb")
    with open(path, "w") as f:
        nbf.write(nb, f)
    print(f"Wrote {path} ({len(cells)} cells)")


def build_pair(cells_spec, stem):
    """Write `<stem>_participant.ipynb` and `<stem>_instructor.ipynb`."""
    build(cells_spec, f"{stem}_participant", instructor=False)
    build(cells_spec, f"{stem}_instructor", instructor=True)
