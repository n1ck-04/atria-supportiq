
_RANK = {"low": 1, "medium": 2, "high": 3, "critical": 4}

def find_unpinned(deps):
    return sorted(d["name"] for d in deps if not d.get("version") or not d.get("hashes"))

def scan_vulnerable(sbom, advisories):
    return sorted(
        f"{item['name']}=={item['version']}"
        for item in sbom
        if item["version"] in advisories.get(item["name"], [])
    )

def severity_gate(findings, min_severity):
    # An unknown severity raises KeyError, so it can never slip through the gate.
    limit = _RANK[min_severity]
    return any(_RANK[finding["severity"]] >= limit for finding in findings)
