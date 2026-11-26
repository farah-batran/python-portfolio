# fix_the_parser.py
LINE = "09:02 FAILED user=Admin ip=192.0.2.7"


def get_time(line):
    """Return the time: the first 5 characters."""
    # semantic: the slice [0:4] stops before the 5th character, so we need [0:5]
    return line[0:5]


def get_user(line):
    """Return the user name in lowercase."""
    start = line.find("user=") + 5
    end = line.find(" ", start)
    user = line[start:end]
    # semantic: lower() returns a new string, so we must keep it
    user = user.lower()
    return user


def is_failed(line):
    """Return True if the line reports a failed login."""
    # semantic: the log says "FAILED" in uppercase, so "failed" never matches
    return "FAILED" in line


def hide_first(user):
    """Return user with its first letter replaced by *."""
    # runtime: strings are immutable (no item assignment), so build a new one
    return "*" + user[1:]


print(f"Time: {get_time(LINE)}")
print(f"User: {get_user(LINE)}")
print(f"Failed: {is_failed(LINE)}")
print(f"Hidden: {hide_first('admin')}")
# runtime: strings have no .len() method, use the len() function
print(f"Length: {len(LINE)}")