
import streamlit as st
import pandas as pd

from machines import get_machines
from database import create_table, save_machines, get_saved_machines
from prediction import predict_condition
from maintenance import get_maintenance_history
from downtime import get_downtime_records
# ---------------- PROFESSIONAL UI STYLE ----------------

st.markdown("""
<style>

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stMetric"] {
    background-color: rgba(128, 128, 128, 0.08);
    border: 1px solid rgba(128, 128, 128, 0.2);
    padding: 15px;
    border-radius: 10px;
}

[data-testid="stSidebar"] {
    border-right: 1px solid rgba(128, 128, 128, 0.2);
}

.stDataFrame {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- PAGE CONFIGURATION ----------------
st.set_page_config(
    page_title="Predictive Maintenance System",
    page_icon="⚙️",
    layout="wide"
)


# ---------------- DATABASE ----------------
create_table()

machine_data = get_machines()
save_machines(machine_data)

df = get_saved_machines()


# ---------------- AI PREDICTION ----------------
df["AI Prediction"] = df.apply(
    lambda row: predict_condition(
        row["temperature"],
        row["vibration"],
        row["pressure"],
        row["rpm"]
    ),
    axis=1
)


# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙️ Industrial System")

st.sidebar.markdown("---")
st.sidebar.write("Navigation")
st.sidebar.write("🏠 System Overview")
st.sidebar.write("🏭 Machine Inventory")
st.sidebar.write("🚨 Maintenance Alerts")
st.sidebar.write("📋 Reports")

st.sidebar.markdown("---")
st.sidebar.caption("AI Predictive Maintenance")
st.sidebar.caption("Version 1.0")


# ---------------- HEADER ----------------
st.title("⚙️ AI-Based Predictive Maintenance System")

st.caption(
    "Industrial Equipment Monitoring | "
    "Sensor Monitoring | Predictive Maintenance"
)

st.markdown("---")


# ---------------- SUMMARY METRICS ----------------
total = len(df)

normal = len(df[df["status"] == "Normal"])
warning = len(df[df["status"] == "Warning"])
critical = len(df[df["status"] == "Critical"])

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Machines", total)
c2.metric("Normal", normal)
c3.metric("Warning", warning)
c4.metric("Critical", critical)

st.markdown("---")


# ---------------- DATABASE VERIFICATION ----------------
st.subheader("Database Verification")

st.write("Total records stored:", len(df))


# ---------------- MACHINE INVENTORY ----------------
st.markdown("---")
st.subheader("🏭 Machine Inventory")

search = st.text_input(
    "Search Machine",
    placeholder="Enter machine ID or name..."
)

status_filter = st.selectbox(
    "Filter by Status",
    ["All", "Normal", "Warning", "Critical"]
)

prediction_filter = st.selectbox(
    "Filter by AI Prediction",
    ["All", "Normal", "Warning", "Critical"]
)


# ---------------- FILTER DATA ----------------
filtered_df = df.copy()

if search:
    filtered_df = filtered_df[
        filtered_df["machine_id"].str.contains(
            search, case=False
        ) |
        filtered_df["machine_name"].str.contains(
            search, case=False
        )
    ]

if status_filter != "All":
    filtered_df = filtered_df[
        filtered_df["status"] == status_filter
    ]

if prediction_filter != "All":
    filtered_df = filtered_df[
        filtered_df["AI Prediction"] == prediction_filter
    ]


# ---------------- MACHINE TABLE ----------------
st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

st.caption(
    f"Displaying {len(filtered_df)} machines"
)

# ---------------- MACHINE REPORT DOWNLOAD ----------------

st.markdown("---")
st.subheader("📥 Download Machine Report")

csv_data = filtered_df.to_csv(index=False).encode("utf-8-sig")

st.download_button(
    label="Download Machine Report (CSV)",
    data=csv_data,
    file_name="machine_report.csv",
    mime="text/csv"
)


# ---------------- AI SUMMARY ----------------
st.markdown("---")
st.subheader("🤖 AI Prediction Summary")

ai_normal = len(df[df["AI Prediction"] == "Normal"])
ai_warning = len(df[df["AI Prediction"] == "Warning"])
ai_critical = len(df[df["AI Prediction"] == "Critical"])

a1, a2, a3 = st.columns(3)

a1.metric("AI Normal", ai_normal)
a2.metric("AI Warning", ai_warning)
a3.metric("AI Critical", ai_critical)


# ---------------- MAINTENANCE ALERTS ----------------
st.markdown("---")
st.subheader("🚨 Maintenance Alerts")

alerts = df[df["status"] == "Critical"]

if len(alerts) > 0:

    for _, machine in alerts.iterrows():

        st.error(
            f"{machine['machine_id']} | "
            f"{machine['machine_name']} | "
            f"Demo Status: {machine['status']} | "
            f"AI Prediction: {machine['AI Prediction']}"
        )

else:

    st.success("No demo critical records detected.")


# ---------------- MACHINE DETAILS ----------------
st.markdown("---")
st.subheader("🔎 Machine Details")

selected_machine = st.selectbox(
    "Select Machine ID",
    df["machine_id"].tolist()
)

machine = df[
    df["machine_id"] == selected_machine
].iloc[0]

st.write("**Machine ID:**", machine["machine_id"])
st.write("**Machine Name:**", machine["machine_name"])
st.write("**Department:**", machine["department"])
st.write("**Temperature:**", machine["temperature"], "°C")
st.write("**Vibration:**", machine["vibration"], "mm/s")
st.write("**Pressure:**", machine["pressure"], "bar")
st.write("**RPM:**", machine["rpm"])
st.write("**Original Status:**", machine["status"])
st.write("**AI Prediction:**", machine["AI Prediction"])



# ---------------- MAINTENANCE HISTORY ----------------

st.markdown("---")
st.subheader("📋 Maintenance History")

maintenance_df = get_maintenance_history()

st.write("Total Maintenance Records:", len(maintenance_df))

completed = len(
    maintenance_df[
        maintenance_df["Status"] == "Completed"
    ]
)

pending = len(
    maintenance_df[
        maintenance_df["Status"] == "Pending"
    ]
)

m1, m2 = st.columns(2)

m1.metric("Completed Records", completed)
m2.metric("Pending Records", pending)

st.markdown("---")

# Maintenance Search
maintenance_search = st.text_input(
    "Search Maintenance Record",
    placeholder="Search Machine ID or Technician..."
)

# Maintenance Status Filter
maintenance_status = st.selectbox(
    "Filter Maintenance Status",
    ["All", "Completed", "Pending"]
)

# Machine-wise Maintenance Filter
maintenance_machine_filter = st.selectbox(
    "Filter Maintenance by Machine",
    ["All Machines"] + df["machine_id"].tolist()
)

# Filter Data
filtered_maintenance = maintenance_df.copy()

if maintenance_search:

    filtered_maintenance = filtered_maintenance[
        filtered_maintenance["Machine ID"].str.contains(
            maintenance_search, case=False
        ) |
        filtered_maintenance["Technician"].str.contains(
            maintenance_search, case=False
        )
    ]

if maintenance_status != "All":

    filtered_maintenance = filtered_maintenance[
        filtered_maintenance["Status"] == maintenance_status
    ]

if maintenance_machine_filter != "All Machines":

    filtered_maintenance = filtered_maintenance[
        filtered_maintenance["Machine ID"]
        == maintenance_machine_filter
    ]

# Maintenance Table
st.dataframe(
    filtered_maintenance,
    use_container_width=True,
    hide_index=True
)

st.caption(
    f"Displaying {len(filtered_maintenance)} maintenance records"
)

# ---------------- MAINTENANCE REPORT DOWNLOAD ----------------

st.markdown("---")
st.subheader("📥 Download Maintenance Report")

maintenance_csv = filtered_maintenance.to_csv(
    index=False
).encode("utf-8-sig")

st.download_button(
    label="Download Maintenance Report (CSV)",
    data=maintenance_csv,
    file_name="maintenance_report.csv",
    mime="text/csv"
)






# ---------------- DOWNTIME TRACKING ----------------

st.markdown("---")
st.subheader("⏱️ Machine Downtime Tracking")

downtime_df = get_downtime_records()

st.write("Total Downtime Records:", len(downtime_df))

total_hours = downtime_df["Duration (Hours)"].sum()

open_records = len(
    downtime_df[downtime_df["Status"] == "Open"]
)

resolved_records = len(
    downtime_df[downtime_df["Status"] == "Resolved"]
)

d1, d2, d3 = st.columns(3)

d1.metric("Total Downtime Hours", round(total_hours, 1))
d2.metric("Open Records", open_records)
d3.metric("Resolved Records", resolved_records)

# ---------------- MACHINE-WISE SUMMARY ----------------

st.markdown("---")
st.subheader("📊 Machine-wise Downtime Summary")

machine_summary = (
    downtime_df.groupby("Machine ID")
    ["Duration (Hours)"]
    .sum()
    .reset_index()
)

machine_summary = machine_summary.sort_values(
    by="Duration (Hours)",
    ascending=False
)

st.dataframe(
    machine_summary,
    use_container_width=True,
    hide_index=True
)

# ---------------- SEARCH & FILTER ----------------

st.markdown("---")

downtime_search = st.text_input(
    "Search Downtime Record",
    placeholder="Search Machine ID..."
)

downtime_status = st.selectbox(
    "Filter Downtime Status",
    ["All", "Open", "Resolved"]
)

downtime_machine_filter = st.selectbox(
    "Filter Downtime by Machine",
    ["All Machines"] + df["machine_id"].tolist()
)

filtered_downtime = downtime_df.copy()

if downtime_search:
    filtered_downtime = filtered_downtime[
        filtered_downtime["Machine ID"].str.contains(
            downtime_search, case=False
        )
    ]

if downtime_status != "All":
    filtered_downtime = filtered_downtime[
        filtered_downtime["Status"] == downtime_status
    ]

if downtime_machine_filter != "All Machines":
    filtered_downtime = filtered_downtime[
        filtered_downtime["Machine ID"]
        == downtime_machine_filter
    ]

st.dataframe(
    filtered_downtime,
    use_container_width=True,
    hide_index=True
)

st.caption(
    f"Displaying {len(filtered_downtime)} downtime records"
)

# ---------------- DOWNTIME REPORT DOWNLOAD ----------------

st.markdown("---")
st.subheader("📥 Download Downtime Report")

downtime_csv = filtered_downtime.to_csv(
    index=False
).encode("utf-8-sig")

st.download_button(
    label="Download Downtime Report (CSV)",
    data=downtime_csv,
    file_name="downtime_report.csv",
    mime="text/csv"
)
# ---------------- MACHINE-WISE DOWNTIME SUMMARY ----------------

st.markdown("---")
st.subheader("📊 Machine-wise Downtime Summary")

downtime_summary = downtime_df.groupby("Machine ID").agg(
    Total_Downtime_Hours=("Duration (Hours)", "sum"),
    Total_Records=("Record ID", "count")
).reset_index()

downtime_summary = downtime_summary.sort_values(
    by="Total_Downtime_Hours",
    ascending=False
)

downtime_summary.columns = [
    "Machine ID",
    "Total Downtime Hours",
    "Total Records"
]

st.dataframe(
    downtime_summary,
    use_container_width=True,
    hide_index=True
)

st.caption("Machines are sorted by total downtime hours.")
# ---------------- MACHINE RISK RANKING ----------------

st.markdown("---")
st.subheader("⚠️ Machine Risk Ranking")

# Find the prediction/status column
risk_columns = [
    "AI Prediction",
    "AI_Prediction",
    "Predicted Status",
    "Prediction",
    "Status"
]

risk_column = None

for column in risk_columns:
    if column in df.columns:
        risk_column = column
        break

if risk_column is not None:

    risk_df = df.copy()

    risk_df["Risk Level"] = risk_df[risk_column].astype(str)

    risk_df["Risk Score"] = risk_df["Risk Level"].apply(
        lambda x: 3 if "critical" in x.lower()
        else 2 if "high" in x.lower()
        else 1 if "medium" in x.lower()
        else 0
    )

    risk_df = risk_df.sort_values(
        by="Risk Score",
        ascending=False
    )

    st.dataframe(
        risk_df[["machine_id", "Risk Level", "Risk Score"]],
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Machines are ordered by the demo risk score. "
        "This ranking is based on synthetic project data."
    )

else:

    st.warning("Prediction column was not found.")
    # ---------------- SENSOR DATA REPORT ----------------

st.markdown("---")
st.subheader("📥 Download Sensor Data Report")

sensor_columns = [
    "machine_id",
    "machine_name",
    "department",
    "temperature",
    "vibration",
    "pressure",
    "rpm",
    "AI Prediction"
]

available_columns = [
    col for col in sensor_columns if col in df.columns
]

sensor_report = df[available_columns].copy()

st.write("Sensor report contains machine sensor readings and available prediction details.")

sensor_csv = sensor_report.to_csv(
    index=False
).encode("utf-8-sig")

st.download_button(
    label="Download Sensor Data Report (CSV)",
    data=sensor_csv,
    file_name="sensor_data_report.csv",
    mime="text/csv"
)
# ---------------- PROJECT INFORMATION ----------------

st.markdown("---")
st.subheader("ℹ️ Project Information")

with st.expander("About This Project"):

    st.write("""
    AI-Based Predictive Maintenance System

    This project demonstrates how machine sensor data can
    be used with a machine learning model to classify
    machine conditions for a maintenance demonstration.

    The system contains 50 synthetic machine records.
    """)

with st.expander("Technology Stack"):

    st.markdown("""
    - **Python:** Main programming language
    - **Streamlit:** Dashboard interface
    - **Pandas:** Data processing
    - **Scikit-learn:** Machine learning model
    - **SQLite:** Database storage
    """)

with st.expander("System Modules"):

    st.markdown("""
    - Machine Inventory
    - AI Condition Prediction
    - Maintenance Alerts
    - Maintenance History
    - Downtime Tracking
    - Machine Risk Ranking
    - CSV Report Downloads
    """)

with st.expander("Project Limitations"):

    st.markdown("""
    - Uses synthetic demonstration data.
    - Predictions are not validated for real industrial use.
    - It is an educational prototype, not an operational
      machine safety or maintenance system.
    """)

st.markdown("---")
# ---------------- DATA QUALITY CHECK ----------------

st.markdown("---")
st.subheader("🛡️ Machine Data Quality Check")

required_columns = [
    "machine_id",
    "temperature",
    "vibration",
    "pressure",
    "rpm"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if not missing_columns:

    missing_values = df[required_columns].isnull().sum().sum()

    duplicate_ids = df["machine_id"].duplicated().sum()

    total_records = len(df)

    q1, q2, q3 = st.columns(3)

    q1.metric("Total Records", total_records)
    q2.metric("Missing Values", int(missing_values))
    q3.metric("Duplicate Machine IDs", int(duplicate_ids))

    if missing_values == 0 and duplicate_ids == 0:

        st.success("Demo data quality check passed.")

    else:

        st.warning("Demo data contains issues that need checking.")

else:

    st.error(
        "Required columns missing: "
        + ", ".join(missing_columns)
    )
    # ---------------- MAINTENANCE PRIORITY RECOMMENDATION ----------------

st.markdown("---")
st.subheader("🛠️ Maintenance Priority Recommendation")

priority_column = None

for column in ["AI Prediction", "Prediction", "Predicted Status", "Status"]:
    if column in df.columns:
        priority_column = column
        break

if priority_column is not None:

    recommendation_df = df.copy()

    recommendation_df["Priority"] = recommendation_df[
        priority_column
    ].astype(str).apply(
        lambda x: "High Review Priority"
        if "critical" in x.lower()
        else "Normal Review"
    )

    recommendation_df["Recommendation"] = recommendation_df[
        "Priority"
    ].apply(
        lambda x: "Review this demo record first"
        if x == "High Review Priority"
        else "Routine review"
    )

    st.dataframe(
        recommendation_df[
            ["machine_id", priority_column, "Priority", "Recommendation"]
        ],
        use_container_width=True,
        hide_index=True
    )

else:

    st.warning("Prediction column not found.")
    # ---------------- PROJECT AUDIT REPORT ----------------

st.markdown("---")
st.subheader("📋 Project Audit Report")

audit_items = [
    ("Machine Inventory", len(df), "Available"),
    ("Downtime Records", len(downtime_df), "Available"),
    ("AI Prediction Module", "Active", "Demo"),
    ("Database", "SQLite", "Connected"),
    ("Sensor Report", "CSV", "Available"),
    ("Data Quality Check", "Included", "Available")
]

audit_df = pd.DataFrame(
    audit_items,
    columns=["Module", "Result", "Status"]
)

st.dataframe(
    audit_df,
    use_container_width=True,
    hide_index=True
)

st.markdown("---")

st.write("Project Audit Summary")

st.success(
    "Project modules are displayed for demonstration. "
    "This audit checks module availability, not model accuracy."
)

st.caption(
    "AI-Based Predictive Maintenance System | "
    "Audit Report | Synthetic Demo Data"
)
# ---------------- FOOTER ----------------
st.markdown("---")

st.caption(
    "AI-Based Predictive Maintenance System | "
    "College Project | Synthetic Demo Data"
)

