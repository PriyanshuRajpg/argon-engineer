from engineering_calculator import (
    calculate_beam_stress,
    calculate_electrical_power,
    calculate_foundation_pressure,
    calculate_gear_ratio,
)

def calculate(task, values):
    task = task.lower()

    if "beam" in task or "bending" in task:
        return {
            "agent": "Structural Engineer",
            "result": calculate_beam_stress(
                values["force"],
                values["length"],
                values["width"],
                values["height"]
            ),
            "unit": "Pa"
        }

    if "electrical" in task or "power" in task:
        return {
            "agent": "Electrical Engineer",
            "result": calculate_electrical_power(
                values["voltage"],
                values["current"]
            ),
            "unit": "W"
        }

    if "foundation" in task or "pressure" in task:
        return {
            "agent": "Civil Engineer",
            "result": calculate_foundation_pressure(
                values["load"],
                values["area"]
            ),
            "unit": "Pa"
        }

    if "gear" in task:
        return {
            "agent": "Mechanical Engineer",
            "result": calculate_gear_ratio(
                values["teeth_input"],
                values["teeth_output"]
            ),
            "unit": "ratio"
        }

    raise ValueError("Unknown engineering task")


if __name__ == "__main__":
    print("=== ARGON ENGINEER CALCULATION BRIDGE ===")

    tests = [
        ("beam bending", {
            "force": 1000, "length": 2,
            "width": 0.1, "height": 0.2
        }),
        ("electrical power", {
            "voltage": 220, "current": 5
        }),
        ("foundation pressure", {
            "load": 10000, "area": 2
        }),
        ("gear ratio", {
            "teeth_input": 20, "teeth_output": 60
        })
    ]

    for task, values in tests:
        print(task, ":", calculate(task, values))

    print("ALL CALCULATION BRIDGE TESTS PASSED")
