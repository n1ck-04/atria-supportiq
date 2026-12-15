
CPU_RATE_PER_VCPU_HR = 0.04048
MEM_RATE_PER_GB_HR = 0.004445

def fargate_task_cost(vcpu, mem_gb, duration_sec):
    hours = duration_sec / 3600
    return round((vcpu * CPU_RATE_PER_VCPU_HR + mem_gb * MEM_RATE_PER_GB_HR) * hours, 2)

# Legal memory sizes (MiB) for each Fargate CPU size.
LEGAL_MEMORY = {
    256: {512, 1024, 2048},
    512: {1024, 2048, 3072, 4096},
    1024: set(range(2048, 8192 + 1, 1024)),
    2048: set(range(4096, 16384 + 1, 1024)),
    4096: set(range(8192, 30720 + 1, 1024)),
}

def _is_pinned(image):
    if "@" in image:
        return True  # pinned by digest
    # Only look after the last slash: registry:5000/app has a port, not a tag.
    return ":" in image.rsplit("/", 1)[-1] and not image.endswith(":latest")


def validate_task_def(td):
    errors = []
    cpu = td.get("cpu")
    if cpu not in LEGAL_MEMORY:
        errors.append("cpu_invalid")
    elif td.get("memory") not in LEGAL_MEMORY[cpu]:
        errors.append("memory_invalid")
    if not td.get("executionRoleArn"):
        errors.append("missing_execution_role")
    for container in td.get("containerDefinitions") or []:
        if not _is_pinned(container.get("image") or ""):
            errors.append(f"image_not_pinned:{container.get('name')}")
    return sorted(errors)


def resolve_secret_env(env, secrets):
    prefix = "secretsmanager://"
    resolved = {}
    for item in sorted(env, key=lambda e: e["name"]):
        value = item["value"]
        if isinstance(value, str) and value.startswith(prefix):
            arn, _, key = value[len(prefix):].partition("#")
            value = secrets.get(arn, {}).get(key, "MISSING") if key else "MISSING"
        resolved[item["name"]] = value
    return resolved
