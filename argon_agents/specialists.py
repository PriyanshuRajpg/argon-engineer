"""ARGON ENGINEER specialist reasoning system."""

class BaseAgent:
    discipline = "general"

    def analyze(self, task):
        return {
            "agent": self.discipline,
            "task": task,
            "workflow": [
                "Understand requirements",
                "Identify known values and assumptions",
                "Select engineering principles",
                "Perform calculations",
                "Check units and constraints",
                "Review deliverables",
            ],
        }


class MechanicalAgent(BaseAgent):
    discipline = "mechanical engineering"


class ElectricalAgent(BaseAgent):
    discipline = "electrical engineering"


class CivilAgent(BaseAgent):
    discipline = "civil engineering"


class StructuralAgent(BaseAgent):
    discipline = "structural engineering"


class EngineeringDispatcher:
    def __init__(self):
        self.agents = {
            "mechanical": MechanicalAgent(),
            "electrical": ElectricalAgent(),
            "civil": CivilAgent(),
            "structural": StructuralAgent(),
        }

    def dispatch(self, disciplines, task):
        results = []
        for discipline in disciplines:
            agent = self.agents.get(discipline)
            if agent:
                results.append(agent.analyze(task))
        return results


def classify_disciplines(task):
    text = task.lower()
    disciplines = []

    if any(word in text for word in ["beam", "bending", "structural", "steel"]):
        disciplines.append("structural")

    if any(word in text for word in ["electrical", "circuit", "voltage", "power"]):
        disciplines.append("electrical")

    if any(word in text for word in ["concrete", "foundation", "civil"]):
        disciplines.append("civil")

    if any(word in text for word in ["gear", "mechanical", "machine", "force"]):
        disciplines.append("mechanical")

    return disciplines or ["mechanical"]
