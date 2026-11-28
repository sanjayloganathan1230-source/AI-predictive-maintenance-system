import random
import pandas as pd


def get_machines():

    random.seed(42)

    machine_names = [
        "CNC Milling Machine",
        "Hydraulic Press",
        "Air Compressor",
        "Conveyor Motor",
        "Injection Molding Machine",
        "Cooling Pump",
        "Robotic Welding Unit",
        "Industrial Fan",
        "Packaging Machine",
        "CNC Lathe"
    ]

    departments = [
        "Production",
        "Assembly",
        "Utilities",
        "Welding",
        "Packaging"
    ]

    machines = []

    for i in range(1, 51):

        name = machine_names[(i - 1) % len(machine_names)]
        department = departments[(i - 1) % len(departments)]

        temperature = round(random.uniform(40, 100), 1)
        vibration = round(random.uniform(1, 10), 2)
        pressure = round(random.uniform(2, 10), 2)
        rpm = random.randint(500, 3000)

        if temperature >= 85 or vibration >= 8:
            status = "Critical"

        elif temperature >= 70 or vibration >= 6:
            status = "Warning"

        else:
            status = "Normal"

        machine = {
            "Machine ID": f"MC-{i:03d}",
            "Machine Name": name,
            "Department": department,
            "Temperature (°C)": temperature,
            "Vibration (mm/s)": vibration,
            "Pressure (bar)": pressure,
            "RPM": rpm,
            "Status": status
        }

        machines.append(machine)

    return pd.DataFrame(machines)