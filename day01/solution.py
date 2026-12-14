def score_backlog(items):
    """Rank backlog items by round(value / effort, 2), highest first.

    Ties are broken by id ascending. Items with effort <= 0 are skipped.
    """
    results = []
    for item in items:
        effort = item["effort"]
        if effort <= 0:
            continue
        score = round(item["value"] / effort, 2)
        results.append((item["id"], score))
    results.sort(key=lambda t: (-t[1], t[0]))
    return results


def validate_user_story(story):
    """Return True only for 'As a <role>, I want <goal>, so that <benefit>'."""
    if not isinstance(story, str) or not story.strip():
        return False
    text = story.strip()
    prefix = "As a "
    if not text.startswith(prefix):
        return False
    rest = text[len(prefix):]
    if ", I want " not in rest:
        return False
    role, rest = rest.split(", I want ", 1)
    if ", so that " not in rest:
        return False
    goal, benefit = rest.split(", so that ", 1)
    return all(part.strip() for part in (role, goal, benefit))
