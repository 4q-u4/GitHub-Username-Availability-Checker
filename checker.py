import argparse
import random
import string
import time
import requests
from colorama import Fore, init as colorama_init

colorama_init(autoreset=True)

AQUA = r"""
                                                                                                      
    ██╗  ██╗ ██████╗       ██╗   ██╗██╗  ██╗    
    ██║  ██║██╔═══██╗      ██║   ██║██║  ██║    
    ███████║██║   ██║█████╗██║   ██║███████║    
    ╚════██║██║▄▄ ██║╚════╝██║   ██║╚════██║    
         ██║╚██████╔╝      ╚██████╔╝     ██║    
         ╚═╝ ╚══▀▀═╝        ╚═════╝      ╚═╝    
                                                                                             
--------------------------------------------------              ...
"""

SESSION = requests.Session()
SESSION.headers.update({
    "User-Agent": "github-username-availability-checker/0.1 (+https://github.com/4q-u4/GitHub-Username-Availability-Checker)"
})
TIMEOUT = 5.0
PROFILE_URL = "https://www.github.com/{username}/"
OUTPUT_FILE = "available2usernames.txt" 

def check_username(username: str) -> str:
    """Return 'taken', 'available', or 'unknown'."""
    try:
        resp = SESSION.get(PROFILE_URL.format(username=username), timeout=TIMEOUT)
    except requests.RequestException:
        return "unknown"
    if resp.status_code == 200:
        return "taken"
    if resp.status_code == 404:
        return "available"
    return "unknown"

def print_banner():
    print(Fore.BLUE + AQUA + Fore.RESET)

def handle_result(username: str, status: str):
    if status == "taken":
        print(Fore.RED + f"USERNAME TAKEN: {username}")
        print(Fore.RED + f"https://github.com/{username}")
    elif status == "available":
        print(Fore.GREEN + f"USERNAME AVAILABLE: {username}")
        try:
            with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
                f.write(username + "\n")
        except OSError:
            print(Fore.YELLOW + "Could not write to output file.")
    else:
        print(Fore.YELLOW + "Request blocked or unknown status. Backing off for 120 seconds...")
        time.sleep(120)

def generate_random_username(length: int = 3) -> str:
    alphabet = list(string.ascii_lowercase) + list("123456789")
    return "".join(random.choice(alphabet) for _ in range(length))

def run_random_loop(sleep_between: float = 0.2):
    while True:
        user = generate_random_username(3)
        status = check_username(user)
        handle_result(user, status)
        time.sleep(sleep_between)

def main():
    parser = argparse.ArgumentParser(
        description="Check GitHub username availability or scan randomly."
    )
    parser.add_argument(
        "--username",
        help="Check a specific username once. If omitted, runs the random scanner.",
        type=str,
    )
    parser.add_argument(
        "--sleep",
        help="Delay in seconds between random checks. Default 0.2",
        type=float,
        default=0.2,
    )
    args = parser.parse_args()

    print_banner()

    if args.username:
        name = args.username.strip()
        status = check_username(name)
        handle_result(name, status)
        return

    run_random_loop(sleep_between=args.sleep)

if __name__ == "__main__":
    main()
