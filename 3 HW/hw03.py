import sys
from pathlib import Path
from colorama import Fore, Style, init

init()

def list_directory(target_path):
    try:
        path = Path(target_path)

        if not path.exists():
            print(f"{Fore.RED}Помилка: Шлях '{target_path}' не існує.{Style.RESET_ALL}")
            return
        if not path.is_dir():
            print(f"{Fore.RED}Помилка: '{target_path}' не є директорією.{Style.RESET_ALL}")
            return


        print(f"{Fore.CYAN}📦 {path.name}{Style.RESET_ALL}")
        

        items = sorted(path.iterdir(), key=lambda x: (not x.is_dir(), x.name))

        for item in items:
            if item.is_dir():
                print(f" ┣ {Fore.BLUE}📂 {item.name}{Style.RESET_ALL}")
                
            else:
                print(f" ┗ {Fore.GREEN}📜 {item.name}{Style.RESET_ALL}")

    except Exception as e:
        print(f"{Fore.RED}Сталася непередбачена помилка: {e}{Style.RESET_ALL}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"{Fore.YELLOW}Будь ласка, вкажіть шлях до директорії: python hw03.py /шлях/до/папки{Style.RESET_ALL}")
    else:
        list_directory(sys.argv[1])