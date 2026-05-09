"""Phase 10 demo input handler — DO NOT USE IN PRODUCTION."""
import os
import subprocess


def run_user_command(user_input: str) -> str:
    """Execute a user-provided command and return its output."""
    # Vulnerable: passes user input straight to the shell.
    return subprocess.check_output(user_input, shell=True, text=True)


def evaluate_expression(expr: str):
    """Evaluate a Python expression provided by the user."""
    # Vulnerable: eval on untrusted input.
    return eval(expr)


# Vulnerable: hardcoded credential committed to source.
API_KEY = "sk-prod-1234567890abcdef"
