from colorama import Fore, Style

def show_banner():
    print(Fore.CYAN + r"""
   ███████╗████████╗ █████╗ ███╗   ██╗██╗  ██╗██╗   ██╗
   ██╔════╝╚══██╔══╝██╔══██╗████╗  ██║██║ ██╔╝╚██╗ ██╔╝
   ███████╗   ██║   ███████║██╔██╗ ██║█████╔╝  ╚████╔╝
   ╚════██║   ██║   ██╔══██║██║╚██╗██║██╔═██╗   ╚██╔╝
   ███████║   ██║   ██║  ██║██║ ╚████║██║  ██╗   ██║
   ╚══════╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝   ╚═╝

            STANKY-WebAssessor (Defensive-Only)
     Legal Web Security Configuration & Analysis Framework
""" + Style.RESET_ALL)

