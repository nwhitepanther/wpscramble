import sys
import random
import os
import subprocess

HOMOGLYPHS = {
    'A': 'А', 'B': 'В', 'E': 'Е', 'H': 'Н', 'K': 'К', 'M': 'М', 'O': 'О', 'P': 'Р', 'T': 'Т', 'X': 'Х', 'Y': 'Ү',
    'a': 'а', 'c': 'с', 'e': 'е', 'i': 'і', 'j': 'ј', 'o': 'о', 'p': 'р', 's': 'ѕ', 'x': 'х', 'y': 'у'
}
ZERO_WIDTH_SPACE = '\u200b'

RED = '\033[91m'
YELLOW = '\033[93m'
GREEN = '\033[92m'
GRAY = '\033[90m'
RESET = '\033[0m'
BOLD = '\033[1m'

def obfuscate_text(input_text):
    scrambled_chars = []
    for char in input_text:
        if char in HOMOGLYPHS and random.random() < 0.70:
            scrambled_chars.append(HOMOGLYPHS[char])
        else:
            scrambled_chars.append(char)
        scrambled_chars.append(ZERO_WIDTH_SPACE)
    return "".join(scrambled_chars)

def copy_to_clipboard(text):
    try:
        process = subprocess.Popen(['xclip', '-selection', 'clipboard'], stdin=subprocess.PIPE, close_fds=True)
        process.communicate(input=text.encode('utf-8'))
    except FileNotFoundError:
        print(f"\n{RED}Error: xclip is not installed. Run 'sudo apt install xclip' first.{RESET}")

def main():
    os.system('clear')
    
    # Perfectly aligned ASCII design
    print(f"{RED}{BOLD}")
    print(" __      __ ___    ___   ___  ___    _    __  __  ___   _    ___ ")
    print(" \\ \\    / /| _ \\  / __| / __|| _ \\  /_\\  |  \\/  || _ ) | |  | __|")
    print("  \\ \\/\\/ / |  _/  \\__ \\| (__ |   / / _ \\ | |\\/| || _ \\ | |__| _| ")
    print("   \\_/\\_/  |_|    |___/ \\___||_|_\\/_/ \\_\\|_|  |_||___/ |____|___|")
    print(f"{RESET}")
    print(f"{RED}___________________________________________________________________________{RESET}\n")
    print(f"    {YELLOW}Made by the notorious White Panther Group{RESET}")
    print(f"    {GREEN}://github.com  |  ://discord.com{RESET}")
    print(f"    {GRAY}WP SCRAMBLE is a simple and lightweight tool to turn anything into{RESET}")
    print(f"    {GRAY}Cyrillic Homoglyphs and Invisible Zero-Width Spaces.{RESET}\n")

    try:
        user_text = input(f" {GREEN}Put your text here: {RESET}")
        if user_text.strip():
            scrambled = obfuscate_text(user_text)
            copy_to_clipboard(scrambled)
            print(f"\n {GREEN}scrambled and copied to clipboard!{RESET}\n")
    except (KeyboardInterrupt, EOFError):
        print("\n\n Exiting...")

if __name__ == "__main__":
    main()

