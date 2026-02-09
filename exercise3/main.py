import sys
from pathlib import Path
from colorama import Fore

def func_is_dir(string, count, directory):
    for path in directory.iterdir():
        if path.is_dir():
            string += f"\n{" "*count}{Fore.BLUE}{path.name}/{Fore.RESET}"
            string += func_is_dir("", count+4, path)
        else:
            string += f"\n{" "*count}{Fore.GREEN}{path.name}{Fore.RESET}"
    return string
        

def main():
    if len(sys.argv) < 2:
        return "Path not found"
    
    directory = Path(sys.argv[1])

    if not directory.is_dir():
        return "Path not found"
    
    string = f"{Fore.BLUE}{str(directory)}/{Fore.RESET}"
    count = 4

    print(func_is_dir(string, count, directory))

if __name__ == "__main__":
    main()