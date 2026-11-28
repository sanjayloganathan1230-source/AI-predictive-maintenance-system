import pandas as pd


# Generate simulated machine downtime records
def get_downtime_records():

    records = [
        {
            "Record ID": "DT-001",
            "Machine ID": "MC-001",
            "Date": "2026-11-20",
            "Duration (Hours)": 2.5,
            "Reason": "Demo Inspection",
            "Status": "Resolved"
        },
        {
            "Record ID": "DT-002",
            "Machine ID": "MC-005",
            "Date": "2026-11-21",
            "Duration (Hours)": 4.0,
            "Reason": "Demo Service Event",
            "Status": "Resolved"
        },
        {
            "Record ID": "DT-003",
            "Machine ID": "MC-010",
            "Date": "2026-11-22",
            "Duration (Hours)": 1.5,
            "Reason": "Demo Equipment Review",
            "Status": "Open"
        },
        {
            "Record ID": "DT-004",
            "Machine ID": "MC-015",
            "Date": "2026-11-23",
            "Duration (Hours)": 3.0,
            "Reason": "Demo Inspection",
            "Status": "Resolved"
        },
        {
            "Record ID": "DT-005",
            "Machine ID": "MC-020",
            "Date": "2026-11-24",
            "Duration (Hours)": 5.5,
            "Reason": "Demo Service Event",
            "Status": "Open"
        },
        {
            "Record ID": "DT-006",
            "Machine ID": "MC-025",
            "Date": "2026-11-25",
            "Duration (Hours)": 2.0,
            "Reason": "Demo Equipment Review",
            "Status": "Resolved"
        },
        {
            "Record ID": "DT-007",
            "Machine ID": "MC-030",
            "Date": "2026-11-26",
            "Duration (Hours)": 6.0,
            "Reason": "Demo Inspection",
            "Status": "Open"
        },
        {
            "Record ID": "DT-008",
            "Machine ID": "MC-035",
            "Date": "2026-11-27",
            "Duration (Hours)": 1.0,
            "Reason": "Demo Service Event",
            "Status": "Resolved"
        },
        {
            "Record ID": "DT-009",
            "Machine ID": "MC-040",
            "Date": "2026-11-26",
            "Duration (Hours)": 3.5,
            "Reason": "Demo Equipment Review",
            "Status": "Open"
        },
        {
            "Record ID": "DT-010",
            "Machine ID": "MC-045",
            "Date": "2026-11-25",
            "Duration (Hours)": 4.5,
            "Reason": "Demo Inspection",
            "Status": "Resolved"
        }
    ]

    return pd.DataFrame(records)