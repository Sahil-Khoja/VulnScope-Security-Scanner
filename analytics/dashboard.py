def build_dashboard(services, vulnerabilities):

    risk = "LOW"

    for vuln in vulnerabilities:

        severity = vuln.get(
            "risk",
            "LOW"
        ).upper()

        if severity == "CRITICAL":
            risk = "CRITICAL"
            break

        elif severity == "HIGH":
            risk = "HIGH"

        elif (
            severity == "MEDIUM"
            and risk != "HIGH"
        ):
            risk = "MEDIUM"

    return {
        "open_ports": len(services),
        "vulnerabilities": len(vulnerabilities),
        "risk": risk
    }