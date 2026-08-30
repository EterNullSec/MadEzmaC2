#!/usr/bin/env python3
"""MadEzma C2 - branding module (ASCII banner + ANSI colors)."""

import sys
from typing import NoReturn

BANNER = r"""
 __  __           _ _____
|  \/  | __ _  __| | ____|_____ __ ___   __ _
| |\/| |/ _` |/ _` |  _| |_  / '_ ` _ \ / _` |
| |  | | (_| | (_| | |___ / /| | | | | | (_| |
|_|  |_|\__,_|\__,_|_____/___|_| |_| |_|\__,_|
"""

TAGLINE = "  MadEzma C2 - AsyncSSH + ngrok command & control framework"

# ANSI color codes
class C:
    RED = "\033[1;31m"
    GREEN = "\033[1;32m"
    YELLOW = "\033[1;33m"
    BLUE = "\033[1;34m"
    MAGENTA = "\033[1;35m"
    CYAN = "\033[1;36m"
    WHITE = "\033[1;37m"
    RESET = "\033[0m"
    DIM = "\033[2m"
    BOLD = "\033[1m"


def color(text: str, ansi: str) -> str:
    """Wrap text with an ANSI color code and reset it."""
    return f"{ansi}{text}{C.RESET}"


def print_banner() -> None:
    """Print the MadEzma ASCII banner and tagline."""
    print(color(BANNER, C.CYAN))
    print(color(TAGLINE, C.DIM))
    print()


def ok(msg: str) -> str:
    """Print a green [ok] message to the console and return the colored string."""
    s = color("[+] " + msg, C.GREEN)
    print(s)
    return s


def fail(msg: str) -> str:
    """Print a red [error] message to the console and return the colored string."""
    s = color("[!] " + msg, C.RED)
    print(s)
    return s


def info(msg: str) -> str:
    """Print a blue [info] message to the console and return the colored string."""
    s = color("[*] " + msg, C.BLUE)
    print(s)
    return s


def warn(msg: str) -> str:
    """Print a yellow [warn] message to the console and return the colored string."""
    s = color("[~] " + msg, C.YELLOW)
    print(s)
    return s


def die(msg: str) -> NoReturn:
    """Print a red [error] message and exit the process with code 1."""
    print(color("[!] " + msg, C.RED))
    sys.exit(1)

