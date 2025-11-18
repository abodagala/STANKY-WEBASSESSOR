from colorama import Fore, Style
import threading

class Color:
    RED = Fore.RED
    GREEN = Fore.GREEN
    YELLOW = Fore.YELLOW
    BLUE = Fore.BLUE
    CYAN = Fore.CYAN
    MAGENTA = Fore.MAGENTA
    RESET = Style.RESET_ALL


print_lock = threading.Lock()

def safe_print(text, color=Color.RESET):
    with print_lock:
        print(color + text + Color.RESET)

