"""ARGON ENGINEER independent verification engine."""

REQUIRED_FIELDS = [
    "requirements",
    "assumptions",
    "method",
    "calculations",
    "units",
    "conclusion",
]

def verify_report(report):
    findings = []

    if not isinstance(report, dict):
        return {
            "passed": False,
            "findings": ["Report must be a dictionary"],
        }

    for field in REQUIRED_FIELDS:
        value = report.get(field)

        if value is None or value == "" or value == []:
            findings.append(f"Missing or empty: {field}")

    if report.get("assumptions") == "none":
        findings.append("Confirm whether assumptions are genuinely unnecessary")

    return {
        "passed": len(findings) == 0,
        "findings": findings,
        "fields_checked": len(REQUIRED_FIELDS),
    }


def verify_calculation(value, unit):
    findings = []

    if not isinstance(value, (int, float)):
        findings.append("Result must be numeric")
    elif not (-float("inf") < value < float("inf")):
        findings.append("Result must be finite")

    if not isinstance(unit, str) or not unit.strip():
        findings.append("A valid unit is required")

    return {
        "passed": len(findings) == 0,
        "findings": findings,
    }


def verification_summary():
    return {
        "reviewer": "ARGON Independent Verification",
        "checks": [
            "Requirements",
            "Assumptions",
            "Method",
            "Calculations",
            "Units",
            "Conclusion",
        ],
    }
