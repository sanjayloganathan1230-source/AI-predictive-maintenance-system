import pandas as pd
from datetime import datetime


# Generate demo maintenance history
def get_maintenance_history():

    records = [
        {
            "Record ID": "MT-001",
            "Machine ID": "MC-001",
            "Maintenance Type": "Inspection",
            "Date": "2026-11-20",
            "Technician": "Technician A",
            "Description": "Demo routine inspection record",
            "Status": "Completed"
        },
        {
            "Record ID": "MT-002",
            "Machine ID": "MC-005",
            "Maintenance Type": "Preventive",
            "Date": "2026-11-21",
            "Technician": "Technician B",
            "Description": "Demo preventive maintenance record",
            "Status": "Completed"
        },
        {
            "Record ID": "MT-003",
            "Machine ID": "MC-010",
            "Maintenance Type": "Inspection",
            "Date": "2026-11-22",
            "Technician": "Technician C",
            "Description": "Demo inspection record",
            "Status": "Pending"
        },
        {
            "Record ID": "MT-004",
            "Machine ID": "MC-015",
            "Maintenance Type": "Service",
            "Date": "2026-11-23",
            "Technician": "Technician A",
            "Description": "Demo service record",
            "Status": "Completed"
        },
        {
            "Record ID": "MT-005",
            "Machine ID": "MC-020",
            "Maintenance Type": "Inspection",
            "Date": "2026-11-24",
            "Technician": "Technician B",
            "Description": "Demo inspection record",
            "Status": "Pending"
        },
        {
            "Record ID": "MT-006",
            "Machine ID": "MC-025",
            "Maintenance Type": "Preventive",
            "Date": "2026-11-25",
            "Technician": "Technician C",
            "Description": "Demo preventive maintenance record",
            "Status": "Completed"
        },
        {
            "Record ID": "MT-007",
            "Machine ID": "MC-030",
            "Maintenance Type": "Service",
            "Date": "2026-11-26",
            "Technician": "Technician A",
            "Description": "Demo service record",
            "Status": "Pending"
        },
        {
            "Record ID": "MT-008",
            "Machine ID": "MC-035",
            "Maintenance Type": "Inspection",
            "Date": "2026-11-27",
            "Technician": "Technician B",
            "Description": "Demo inspection record",
            "Status": "Completed"
        },
        {
            "Record ID": "MT-009",
            "Machine ID": "MC-040",
            "Maintenance Type": "Preventive",
            "Date": "2026-11-26",
            "Technician": "Technician C",
            "Description": "Demo preventive maintenance record",
            "Status": "Pending"
        },
        {
            "Record ID": "MT-010",
            "Machine ID": "MC-045",
            "Maintenance Type": "Inspection",
            "Date": "2026-11-25",
            "Technician": "Technician A",
            "Description": "Demo inspection record",
            "Status": "Completed"
        }
    ]

    return pd.DataFrame(records)


# Add a demo maintenance record
def add_maintenance_record(
    machine_id,
    maintenance_type,
    technician,
    description
):

    new_record = {
        "Record ID": f"MT-{datetime.now().strftime('%H%M%S')}",
        "Machine ID": machine_id,
        "Maintenance Type": maintenance_type,
        "Date": datetime.now().strftime("%Y-%m-%d"),
        "Technician": technician,
        "Description": description,
        "Status": "Pending"
    }

    return new_record