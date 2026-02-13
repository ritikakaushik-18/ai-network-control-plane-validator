def detect_overlapping_subnets(router):
    networks = []

    for iface in router.interfaces.values():
        for existing in networks:
            if iface.network.overlaps(existing):
                return "Overlapping subnet detected between interfaces."
        networks.append(iface.network)

    return None

def detect_duplicate_ips(router):
    ips = set()

    for iface in router.interfaces.values():
        if iface.ip in ips:
            return "Duplicate IP address detected."
        ips.add(iface.ip)

    return None

def validate_router(router):
    issues = []

    overlap = detect_overlapping_subnets(router)
    if overlap:
        issues.append(overlap)

    duplicate = detect_duplicate_ips(router)
    if duplicate:
        issues.append(duplicate)

    return issues
