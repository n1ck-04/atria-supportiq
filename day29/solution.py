def burndown_remaining(total_points, completed_per_day):
    """Return remaining points after each day (never below 0)."""
    remaining = total_points
    history = []
    for done in completed_per_day:
        remaining = max(0, remaining - done)
        history.append(remaining)
    return history

def next_version(current, labels):
    """Return the next semver from merged-PR labels (breaking>feature>fix)."""
    major, minor, patch = (int(part) for part in current.split("."))
    if "breaking" in labels:
        major, minor, patch = major + 1, 0, 0
    elif "feature" in labels:
        minor, patch = minor + 1, 0
    elif "fix" in labels:
        patch += 1
    return f"{major}.{minor}.{patch}"

def changelog_buckets(prs):
    """Bucket PR titles by label into Added/Changed/Fixed/Other."""
    buckets = {"Added": [], "Changed": [], "Fixed": [], "Other": []}
    section = {"feature": "Added", "breaking": "Changed", "fix": "Fixed"}
    for pr in prs:
        buckets[section.get(pr.get("label"), "Other")].append(pr["title"])
    return buckets
