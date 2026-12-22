import re
import subprocess
import sys
from pathlib import Path


def read_args():
    args = sys.argv[1:4]
    args += [None] * (3 - len(args))

    if args[0] is None:
        args[0] = "show"  # default option
    return tuple(args)


def load_file():
    ALIASES_FILENAME = ".bash_aliases"
    aliases_file = Path.home() / ALIASES_FILENAME
    if not aliases_file.exists():
        print(f"Aliases file not found: {aliases_file}")
        return
    return aliases_file


def load_aliases(file):
    with open(file, "r", encoding="utf-8") as f:
        content = f.read()
    # find aliases
    pattern = r"alias ([\w-]+)='(.*)'"
    aliases = dict(re.findall(pattern, content, re.MULTILINE))
    return aliases


def add_alias(alias, alias_cmd):
    ALIASES_FILENAME = ".bash_aliases"
    aliases_file = Path.home() / ALIASES_FILENAME
    if not aliases_file.exists():
        print(f"Aliases file not found: {aliases_file}")
        return

    with open(aliases_file, "a+", encoding="utf-8") as f:
        f.seek(0)
        content = f.read()
        if content[len(content) - 1] != "\n":
            f.write("\n")
        f.write(f"alias {alias}='{alias_cmd}'\n")


def edit_alias(file):
    subprocess.run(["micro", str(file)])


def show_aliases(aliases, alias_key=False):
    if alias_key:
        if aliases.get(alias_key) is not None:
            print(f"{alias_key}: {aliases[alias_key]}")
        else:
            print(f"Alias '{alias_key}' not found.")
        return

    for alias, cmd in aliases.items():
        print(f"{alias:<6}:{cmd}")


def show_help():
    LINE = "\n"
    content = (
        "Options:"
        f"{LINE}{'add':<5}: Add a new alias. $ qalias add test 'echo test'"
        f"{LINE}{'edit':<5}: Opens the .bash_aliases file with micro."
        f"{LINE}{'show':<5}: Prints an existed alias. $ qalias show test"
        f"{LINE}{'check':<5}: Checks if alias exists and prints it. $ qalias check test"
        f"{LINE}{'help':<5}: Displays help instructions"
    )
    print(content)


def run_options(option, alias, alias_cmd, file):
    match option:
        case "add":
            add_alias(alias, alias_cmd)

        case "edit":
            edit_alias(file)
        case "show":
            all_aliases = load_aliases(file)
            show_aliases(all_aliases)
        case "check":
            all_aliases = load_aliases(file)
            show_aliases(all_aliases, alias)
        case "help":
            show_help()
        case _:
            print("No valid Option")


def main() -> None:
    file = load_file()

    option, alias, alias_cmd = read_args()

    run_options(option, alias, alias_cmd, file)
