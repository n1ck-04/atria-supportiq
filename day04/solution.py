OPERATORS = ("==", ">=", "<=")


def parse_requirement(line):
    """Parse one requirements line into (name, operator, version).

    Returns None for blank lines and comments, and (name, '', '') when the
    line has no recognised operator.
    """
    text = line.strip()
    if not text or text.startswith("#"):
        return None
    text = text.split("#", 1)[0].strip()
    for op in OPERATORS:
        if op in text:
            name, version = text.split(op, 1)
            return (name.strip(), op, version.strip())
    return (text, "", "")


def find_unpinned(lines):
    """Return sorted names of packages not pinned with ==."""
    unpinned = []
    for line in lines:
        parsed = parse_requirement(line)
        if parsed is not None and parsed[1] != "==":
            unpinned.append(parsed[0])
    return sorted(unpinned)


def resolve_versions(lines):
    """Return sorted (name, version) tuples for every ==-pinned package."""
    pinned = []
    for line in lines:
        parsed = parse_requirement(line)
        if parsed is not None and parsed[1] == "==":
            pinned.append((parsed[0], parsed[2]))
    return sorted(pinned)
