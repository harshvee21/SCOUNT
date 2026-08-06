import re


def validate_target(target):

    pattern = r"^([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}$"

    if re.match(pattern, target):
        return True

    return False