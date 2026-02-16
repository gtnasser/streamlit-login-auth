from __future__ import annotations
__version__ = "1.0.0"

def do_auth(user: str, password: str) -> bool:
    """
    Hardcode check. A real validation will be implemented soon.
    """
    # Exemplo hardcoded
    if user == "admin" and password == "1234":
        return True
    return False