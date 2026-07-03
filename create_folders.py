#!/usr/bin/env python3
"""
Folder Template Creator
Creates a standard folder structure for research workflows.

Usage:
    python create_folders.py                      # interactive
    python create_folders.py project MyProject    # direct
    python create_folders.py thesis PhD_Thesis ~/work   # with parent dir

Templates: project, manuscript, thesis, fieldtrip
"""

import sys
import os

# ---------------------------------------------------------------------------
# Templates: each is a list of folders to create inside the root.
# Add or edit folders here to change a template. Use "/" for nesting.
# ---------------------------------------------------------------------------
TEMPLATES = {
    "project": [
        "data/raw",
        "data/processed",
        "scripts",
        "figures",
        "output",
        "docs",
    ],
    "manuscript": [
        "manuscript/drafts",
        "manuscript/final",
        "figures",
        "tables",
        "references",
        "supplementary",
        "submission/cover_letter",
        "submission/responses",
    ],
    "thesis": [
        "frontmatter",
        "chapters",
        "figures",
        "tables",
        "data",
        "references",
        "appendices",
        "drafts",
    ],
    "fieldtrip": [
        "field_data/gps",
        "field_data/samples",
        "field_data/measurements",
        "photos",
        "notes",
        "maps",
        "logistics",
        "reports",
    ],
}


def create_structure(template, name, parent="."):
    if template not in TEMPLATES:
        print(f"Unknown template: {template}")
        print("Choose from:", ", ".join(TEMPLATES))
        return False

    root = os.path.join(os.path.expanduser(parent), name)
    if os.path.exists(root):
        print(f"'{root}' already exists. Aborting so nothing gets overwritten.")
        return False

    for folder in TEMPLATES[template]:
        path = os.path.join(root, folder)
        os.makedirs(path, exist_ok=True)
        # .gitkeep so empty folders are tracked by git
        open(os.path.join(path, ".gitkeep"), "w").close()

    # root README stub
    with open(os.path.join(root, "README.md"), "w", encoding="utf-8") as f:
        f.write(f"# {name}\n\n_{template} workspace created with Folder Template Creator._\n")

    print(f"Created '{template}' structure in: {root}")
    for folder in TEMPLATES[template]:
        print("  ", folder)
    return True


def interactive():
    print("Folder Template Creator")
    print("Templates:", ", ".join(TEMPLATES))
    template = input("Template: ").strip().lower()
    name = input("Project/folder name: ").strip()
    parent = input("Where to create it (Enter = current folder): ").strip() or "."
    if not name:
        print("No name given. Aborting.")
        return
    create_structure(template, name, parent)


def main():
    args = sys.argv[1:]
    if not args:
        interactive()
    elif len(args) == 1:
        print("Usage: python create_folders.py <template> <name> [parent_dir]")
    else:
        template = args[0].lower()
        name = args[1]
        parent = args[2] if len(args) > 2 else "."
        create_structure(template, name, parent)


if __name__ == "__main__":
    main()
