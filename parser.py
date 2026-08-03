# parser.py
# Takes raw input string and breaks it into command + arguments

def parse_input(raw_input):
    parts = raw_input.strip().split()

    if not parts:
        return None, None, []

    if parts[0] != "met":
        return None, None, []

    if len(parts) < 2:
        return "met", None, []

    command = parts[1]
    args = parts[2:]

    return "met", command, args