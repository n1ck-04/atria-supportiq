
def is_allowed(rules, port, source_ip):
    """rules: list of {'from_port','to_port','cidr'} inbound allow rules.
    Return True if a rule admits (port, source_ip)."""
    return any(
        rule["from_port"] <= port <= rule["to_port"] and _in_cidr(source_ip, rule["cidr"])
        for rule in rules
    )

def _ip_to_int(ip):
    a, b, c, d = (int(part) for part in ip.split("."))
    return (a << 24) | (b << 16) | (c << 8) | d

def _in_cidr(ip, cidr):
    network, _, prefix = cidr.partition("/")
    host_bits = 32 - int(prefix or 32)
    # Dropping the host bits leaves only the network part to compare.
    return _ip_to_int(ip) >> host_bits == _ip_to_int(network) >> host_bits


def open_to_internet(rules):
    """Return the sorted list of distinct ports reachable from 0.0.0.0/0."""
    ports = set()
    for rule in rules:
        if rule["cidr"] == "0.0.0.0/0":
            ports.update(range(rule["from_port"], rule["to_port"] + 1))
    return sorted(ports)
