# Folder Template Creator

A small tool to set up a consistent folder structure for research workflows. Pick a template, give it a name, and it builds the directory tree for you. Useful for keeping projects, manuscripts, theses, and fieldwork organized the same way every time.

## Templates

```
project/                 manuscript/              thesis/                fieldtrip/
├── data/                ├── manuscript/          ├── frontmatter/       ├── field_data/
│   ├── raw/             │   ├── drafts/          ├── chapters/          │   ├── gps/
│   └── processed/       │   └── final/           ├── figures/           │   ├── samples/
├── scripts/             ├── figures/             ├── tables/            │   └── measurements/
├── figures/             ├── tables/              ├── data/              ├── photos/
├── output/              ├── references/          ├── references/        ├── notes/
└── docs/                ├── supplementary/       ├── appendices/        ├── maps/
                         └── submission/          └── drafts/            ├── logistics/
                             ├── cover_letter/                           └── reports/
                             └── responses/
```

Each template also drops a `README.md` in the root, and a `.gitkeep` in every folder so empty folders are tracked by git.

## Usage

### Python (Windows, macOS, Linux)

```bash
# interactive
python create_folders.py

# direct
python create_folders.py project MyProject

# create inside a specific parent folder
python create_folders.py thesis PhD_Thesis ~/work
```

No external libraries needed — just Python 3.

### Windows (no Python)

Double-click `create_folders.bat`, or run it from CMD. It shows a menu, asks for a name, and builds the folders in the current directory.

## Customizing

Open `create_folders.py` and edit the `TEMPLATES` dictionary. Each template is just a list of folders; use `/` for nesting. Add your own template by adding a new entry. (Update `create_folders.bat` too if you want the same change on the menu version.)

## License

MIT — free to use and modify.
