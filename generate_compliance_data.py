import pandas as pd
import random
from datetime import datetime, timedelta

# ISO 27001 Controls (sample)
iso_controls = [
    "A.5.1 - Information Security Policies",
    "A.6.1 - Internal Organization",
    "A.7.1 - Prior to Employment",
    "A.8.1 - Responsibility for Assets",
    "A.9.1 - Access Control Policy",
    "A.10.1 - Cryptographic Controls",
    "A.11.1 - Secure Areas",
    "A.12.1 - Operational Procedures",
    "A.13.1 - Network Security Management",
    "A.14.1 - Security in Development",
    "A.15.1 - Supplier Relationships",
    "A.16.1 - Incident Management",
    "A.17.1 - Business Continuity",
    "A.18.1 - Compliance with Legal Requirements",
]

# NIS2 Requirements (sample)
nis2_controls = [
    "NIS2-001 - Risk Management Framework",
    "NIS2-002 - Incident Handling Procedures",
    "NIS2-003 - Business Continuity Planning",
    "NIS2-004 - Supply Chain Security",
    "NIS2-005 - Network Security Measures",
    "NIS2-006 - Access Control Mechanisms",
    "NIS2-007 - Encryption Implementation",
    "NIS2-008 - Vulnerability Management",
    "NIS2-009 - Security Awareness Training",
    "NIS2-010 - Logging and Monitoring",
]

# GDPR Requirements (sample)
gdpr_controls = [
    "GDPR-Art.5 - Principles of Data Processing",
    "GDPR-Art.6 - Lawfulness of Processing",
    "GDPR-Art.25 - Data Protection by Design",
    "GDPR-Art.30 - Records of Processing Activities",
    "GDPR-Art.32 - Security of Processing",
    "GDPR-Art.33 - Breach Notification",
    "GDPR-Art.35 - Data Protection Impact Assessment",
]

# Combine all controls
all_controls = iso_controls + nis2_controls + gdpr_controls

# Generate dataset
data = []
for i, control in enumerate(all_controls, start=1):
    # Determine framework
    if control.startswith("A."):
        framework = "ISO 27001"
    elif control.startswith("NIS2"):
        framework = "NIS2"
    else:
        framework = "GDPR"
    
    # Random status
    status = random.choices(
        ["Compliant", "Partially Compliant", "Non-Compliant"],
        weights=[60, 25, 15]  # 60% compliant, 25% partial, 15% non-compliant
    )[0]
    
    # Risk level
    if status == "Non-Compliant":
        risk = random.choices(["High", "Medium", "Low"], weights=[50, 35, 15])[0]
    elif status == "Partially Compliant":
        risk = random.choices(["High", "Medium", "Low"], weights=[20, 60, 20])[0]
    else:
        risk = "Low"
    
    # Owner (random team member)
    owners = ["Alice Johnson", "Bob Smith", "Carol Martinez", "David Chen", "Emma Wilson", "Frank Brown"]
    owner = random.choice(owners)
    
    # Due date (random between -30 days and +90 days from today)
    days_offset = random.randint(-30, 90)
    due_date = datetime.now() + timedelta(days=days_offset)
    
    # Remediation status
    if status == "Compliant":
        remediation_status = "Closed"
    else:
        remediation_status = random.choices(
            ["Open", "In Progress", "Closed"],
            weights=[30, 50, 20]
        )[0]
    
    # Last audit date
    last_audit = datetime.now() - timedelta(days=random.randint(30, 180))
    
    # Finding description
    if status != "Compliant":
        findings = [
            "Missing documentation",
            "Incomplete implementation",
            "Policy not up to date",
            "Controls not tested",
            "Evidence not provided",
            "Process not formalized",
            "Training not completed",
            "Review overdue"
        ]
        finding = random.choice(findings)
    else:
        finding = "No issues identified"
    
    data.append({
        "Control_ID": f"CTRL-{i:03d}",
        "Control_Name": control,
        "Framework": framework,
        "Status": status,
        "Risk_Level": risk,
        "Owner": owner,
        "Due_Date": due_date.strftime("%Y-%m-%d"),
        "Remediation_Status": remediation_status,
        "Last_Audit_Date": last_audit.strftime("%Y-%m-%d"),
        "Finding": finding,
        "Priority": "High" if risk == "High" and status != "Compliant" else "Medium" if risk == "Medium" else "Low"
    })

# Create DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv("compliance_data.csv", index=False)

print("✅ Mock compliance data generated successfully!")
print(f"📊 Total controls: {len(df)}")
print(f"✅ Compliant: {len(df[df['Status'] == 'Compliant'])}")
print(f"⚠️ Partially Compliant: {len(df[df['Status'] == 'Partially Compliant'])}")
print(f"❌ Non-Compliant: {len(df[df['Status'] == 'Non-Compliant'])}")
print(f"\n📁 Data saved to: compliance_data.csv")
