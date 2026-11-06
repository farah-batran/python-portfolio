# fix_the_functions.py


def print_header():
    """Display the report header."""
    print("=" * 30)
    print("LOGIN REPORT")
    print("=" * 30)


def lock_minutes(failed, minutes=15):
    """Return failed * minutes if failed >= 3, else 0."""
    if failed >= 3:
        total = failed * minutes
        # semantic: the function always returned 0, total was never returned
        return total
    return 0


def login_line(username, failed):
    """Return one line of the report."""
    minutes = lock_minutes(failed)
    return f"{username}: {failed} failed, locked {minutes} min"


# runtime: print_header() was called before it was defined (NameError)
print_header()
# runtime: the parameter is named username, not user (TypeError)
print(login_line(username="sara", failed=4))
# semantic: the returned line was never printed
print(login_line("omar", 1))