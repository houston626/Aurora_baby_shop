import os

IGNORE_DIRS = {
    "venv",
    ".venv",
    "__pycache__",
    ".git",
    ".idea",
    ".vscode",
    ".pytest_cache",
    ".mypy_cache",
    "node_modules",
    "site-packages",
    "Include",
    "Lib",
    "Scripts",
}

IGNORE_EXTENSIONS = {".pyc"}

def should_ignore(path, root):
    name = os.path.basename(path)

    # Всегда оставляем корневую static
    if os.path.relpath(path, root).startswith("static"):
        return False

    if name in IGNORE_DIRS:
        return True

    if any(name.endswith(ext) for ext in IGNORE_EXTENSIONS):
        return True

    return False


def build_tree(start_path, prefix="", root=None, lines=None):
    if root is None:
        root = start_path
    if lines is None:
        lines = []

    items = sorted(os.listdir(start_path))

    visible_items = [
        item for item in items
        if not should_ignore(os.path.join(start_path, item), root)
    ]

    for index, item in enumerate(visible_items):
        path = os.path.join(start_path, item)
        connector = "└── " if index == len(visible_items) - 1 else "├── "
        lines.append(prefix + connector + item)

        if os.path.isdir(path):
            extension = "    " if index == len(visible_items) - 1 else "│   "
            build_tree(path, prefix + extension, root, lines)

    return lines


if __name__ == "__main__":
    tree_lines = build_tree(".")
    with open("structure.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(tree_lines))
