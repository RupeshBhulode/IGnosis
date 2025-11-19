import re

re_username = re.compile(r"^[a-z]{4,}$")
re_name = re.compile(r"^[A-Za-z]+$")
re_password = re.compile(r"^[A-Za-z0-9]+$")


def validate_data(data):
    # username validation
    if not re_username.match(data.username):
        return "username check failed"

    # password validation
    pwd = data.password
    if (
        len(pwd) < 5
        or not any(c.isupper() for c in pwd)
        or not any(c.islower() for c in pwd)
        or not any(c.isdigit() for c in pwd)
        or not re_password.match(pwd)
    ):
        return "password check failed"

    # fname / lname validation
    if not re_name.match(data.fname) or not re_name.match(data.lname):
        return "fname or lname check failed"

    return None
