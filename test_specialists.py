from argon_engineer import classify_disciplines
from argon_agents import EngineeringDispatcher

tasks = [
    "Calculate bending stress in a steel beam",
    "Design an electrical power circuit",
    "Analyze a concrete foundation",
    "Calculate mechanical gear forces",
]

dispatcher = EngineeringDispatcher()

for task in tasks:
    disciplines = classify_disciplines(task)
    results = dispatcher.dispatch(disciplines, task)

    print("\nTASK:", task)
    print("DISCIPLINES:", disciplines)
    print("AGENTS:", len(results))

    for result in results:
        print("AGENT:", result["agent"])
        print("WORKFLOW:", result["workflow"])

print("\nARGON ENGINEER SPECIALIST TEST COMPLETE")
