from argon_agents import (
    classify_disciplines,
    EngineeringDispatcher
)

def test_classification():
    cases = {
        "Calculate bending stress in a steel beam": "structural",
        "Design an electrical power circuit": "electrical",
        "Analyze a concrete foundation": "civil",
        "Calculate mechanical gear forces": "mechanical"
    }

    for task, expected in cases.items():
        result = classify_disciplines(task)
        assert expected in result, (
            f"Failed: {task} -> {result}"
        )
        print("PASS:", task)

def test_dispatcher():
    dispatcher = EngineeringDispatcher()

    tasks = [
        "Calculate bending stress in a steel beam",
        "Design an electrical power circuit",
        "Analyze a concrete foundation",
        "Calculate mechanical gear forces"
    ]

    for task in tasks:
        disciplines = classify_disciplines(task)
        results = dispatcher.dispatch(disciplines, task)

        assert results, f"No agents dispatched for {task}"

        print("\nTASK:", task)
        for result in results:
            print("AGENT:", result["agent"])
            print("WORKFLOW:", result["workflow"])

def main():
    print("=== ARGON ENGINEER INTEGRATION TEST ===")

    test_classification()
    test_dispatcher()

    print("\nALL INTEGRATION TESTS PASSED")

if __name__ == "__main__":
    main()
