import os
from colorama import Fore, Style, init

# Initialize Colorama
init(autoreset=True)


def print_banner():
    banner = f"""
{Fore.CYAN}
============================================================
            PYTHON VULNERABILITY SCANNER
============================================================

{Fore.YELLOW}
Network Reconnaissance & Vulnerability Assessment

{Fore.GREEN}
Educational Use Only - Authorized Targets Only
{Style.RESET_ALL}
"""
    print(banner)


def create_directories():
    """
    Create required project directories.
    """
    os.makedirs("reports", exist_ok=True)
    os.makedirs("logs", exist_ok=True)


def print_section(title):
    """
    Print formatted section heading.
    """
    print(
        f"\n{Fore.CYAN}"
        + "=" * 60
        + f"\n{title}"
        + f"\n{'=' * 60}"
        + Style.RESET_ALL
    )


def print_success(message):
    print(
        f"{Fore.GREEN}[+] {message}"
        + Style.RESET_ALL
    )


def print_warning(message):
    print(
        f"{Fore.YELLOW}[!] {message}"
        + Style.RESET_ALL
    )


def print_error(message):
    print(
        f"{Fore.RED}[-] {message}"
        + Style.RESET_ALL
    )


def print_info(message):
    print(
        f"{Fore.BLUE}[*] {message}"
        + Style.RESET_ALL
    )


if __name__ == "__main__":
    create_directories()

    print_banner()

    print_section("TESTING OUTPUT")

    print_success("Host discovered")
    print_info("Scanning ports...")
    print_warning("Potential vulnerability detected")
    print_error("Connection timeout")