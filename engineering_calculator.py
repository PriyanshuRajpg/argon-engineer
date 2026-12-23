import math

def calculate_beam_stress(force, length, width, height):
    moment = force * length / 4
    inertia = width * height**3 / 12
    stress = (moment * height / 2) / inertia
    return stress

def calculate_electrical_power(voltage, current):
    return voltage * current

def calculate_foundation_pressure(load, area):
    if area <= 0:
        raise ValueError("Area must be positive")
    return load / area

def calculate_gear_ratio(teeth_input, teeth_output):
    if teeth_input <= 0:
        raise ValueError("Input teeth must be positive")
    return teeth_output / teeth_input

if __name__ == "__main__":
    print("=== ARGON ENGINEER CALCULATOR ===")
    print("Beam stress:", calculate_beam_stress(1000, 2, 0.1, 0.2), "Pa")
    print("Electrical power:", calculate_electrical_power(220, 5), "W")
    print("Foundation pressure:", calculate_foundation_pressure(10000, 2), "Pa")
    print("Gear ratio:", calculate_gear_ratio(20, 60))
    print("CALCULATOR READY")
