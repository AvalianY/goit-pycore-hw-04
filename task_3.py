import sys
from pathlib import Path
from colorama import init, Fore, Style

init(autoreset=True)

def print_directory_structure(path, indent=""):
    try:
        for item in path.iterdir():
            if item.is_dir():
                print(f"{indent}{Fore.BLUE}{item.name}{Style.RESET_ALL}")
                print_directory_structure(item, indent + "    ")
            else:
                print(f"{indent}{Fore.GREEN}{item.name}{Style.RESET_ALL}")
    except PermissionError:
        print(f"{indent}{Fore.RED}Permission denied: {path.name}{Style.RESET_ALL}")

def main():
    if len(sys.argv) != 2:
        print("Usage: python task3.py /path/to/directory")
        return
    directory_path = Path(sys.argv[1])

    if not directory_path.exists():
        print("Error: path does not exist.")
        return

    if not directory_path.is_dir():
        print("Error: path is not a directory.")
        return

    print(f"{Fore.YELLOW}{directory_path.name}{Style.RESET_ALL}")
    print_directory_structure(directory_path)

if __name__ == "__main__":
    main()