# Quick Alias

A simple Python CLI to list, check, add and edit the aliases in `~/.bash_aliases`. The command is `qalias`.

## Requirements

- Linux with Bash
- Python 3.15+
- [uv](https://docs.astral.sh/uv/)
- [micro](https://micro-editor.github.io/) (for `qalias edit`)

The `~/.bash_aliases` file must exist and be loaded by your `~/.bashrc`:

```bash
touch ~/.bash_aliases
```

```bash
# add to ~/.bashrc
if [ -f ~/.bash_aliases ]; then
    . ~/.bash_aliases
fi
```

## Installation

```bash
git clone <repository-url>
cd quick-alias
uv tool install -e . --force
```

## Usage

| Command | Description |
|---|---|
| `qalias` | Lists all aliases |
| `qalias show` | Lists all aliases |
| `qalias check <name>` | Shows a specific alias |
| `qalias add <name> '<command>'` | Adds a new alias |
| `qalias edit` | Opens the aliases file in micro |
| `qalias help` | Shows the help message |

Example:

```bash
qalias add gs 'git status'
qalias check gs
```

## Reload

Add an alias inside the `~/.bash_aliases` file:

```bash
alias reload='source ~/.bashrc'
```
then load the new config:
```bash
source ~/.bashrc
```

## Development

```bash
uv run poe install
```

## Limitations

- Only aliases in the `alias name='command'` format are listed.
- `add` doesn't check whether the alias already exists; the last definition wins.