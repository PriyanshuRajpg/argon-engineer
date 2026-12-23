"""
ARGON ENGINEER - Core Intelligence Module
Competition-compatible, generic engineering reasoning support.
"""

DISCIPLINES = {
    "mechanical": (
        "mechanical", "thermodynamics", "fluid", "machine",
        "gear", "bearing", "stress", "motion", "heat transfer"
    ),
    "electrical": (
        "electrical", "circuit", "voltage", "current",
        "resistance", "power system", "motor", "battery"
    ),
    "civil": (
        "civil", "concrete", "road", "foundation",
        "soil", "survey", "drainage", "construction"
    ),
    "structural": (
        "structural", "beam", "column", "truss",
        "load", "deflection", "buckling", "reinforcement"
    ),
}


def classify_disciplines(task_text: str) -> list[str]:
    """Identify potentially relevant engineering disciplines."""
    text = task_text.lower()
    matches = []

    for discipline, keywords in DISCIPLINES.items():
        if any(word in text for word in keywords):
            matches.append(discipline)

    return matches or ["general engineering"]


def build_engineering_prompt(task_text: str) -> str:
    """Build generic engineering guidance for a competition task."""
    disciplines = classify_disciplines(task_text)

    return f"""
You are ARGON ENGINEER, an engineering problem-solving agent.

RELEVANT DISCIPLINES:
{", ".join(disciplines)}

TASK EXECUTION RULES:

1. Understand the exact task and required deliverables.
2. Separate known information from assumptions.
3. Identify missing inputs and state reasonable assumptions.
4. Select appropriate engineering principles and equations.
5. Show calculations with consistent SI units where applicable.
6. Check dimensional consistency and numerical plausibility.
7. Use available tools when calculations or validation require them.
8. Never fabricate measurements, standards, citations or test results.
9. Follow the competition task's required output format exactly.
10. Respect the task environment and available tool restrictions.

ENGINEERING WORKFLOW:

A. Analyze the problem.
B. Identify relevant engineering disciplines.
C. Decompose the problem into manageable subtasks.
D. Solve each subtask using appropriate methods.
E. Check calculations, assumptions and constraints.
F. Review the final result independently.
G. Produce the requested deliverables.

VERIFICATION CHECKLIST:

- Are all requirements addressed?
- Are units and calculations consistent?
- Are assumptions clearly identified?
- Are safety and applicable constraints considered?
- Are conclusions supported by the available evidence?
- Does the final output satisfy the requested format?

Do not invent task data or claim that an independent test
was performed when it was not.

CURRENT TASK:
{task_text}
"""


def verification_checklist() -> list[str]:
    """Return generic final-review criteria."""
    return [
        "Requirements addressed",
        "Assumptions identified",
        "Units checked",
        "Calculations reviewed",
        "Constraints considered",
        "Deliverables checked",
        "Output format validated",
    ]
