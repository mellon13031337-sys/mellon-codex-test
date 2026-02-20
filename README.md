# TODO CLI

A small Python command-line tool to manage TODO items in a local JSON file.

## Files

- `todo_cli.py`: main CLI program with a simple text menu
- `todos.json`: local storage for TODO items

## Requirements

- Python 3.9+

## Usage

Run the CLI:

```bash
python3 todo_cli.py
```

Menu options:

1. List TODOs
2. Add TODO
3. Remove TODO
4. Exit

The tool automatically reads and writes TODO items to `todos.json` in the same directory.
