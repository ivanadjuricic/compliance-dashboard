# 🔒 Security Compliance Dashboard

> Interactive dashboard for tracking security compliance across ISO 27001, NIS2, and GDPR frameworks

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python)
![Dash](https://img.shields.io/badge/Dash-Interactive-green)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-orange)

---

## 📋 Project Overview

**⚠️ Project Context:**

This compliance tracking dashboard was created as a **portfolio demonstration project** for the Junior Security Compliance Analyst role at A1 Competence Delivery Center. 

**Purpose:**  
- Demonstrate understanding of compliance tracking workflows
- Show ability to work with data visualization and reporting concepts
- Illustrate analytical thinking applied to security compliance use cases

**Important Notes:**
- This is a **learning project** built with Python/Plotly Dash to understand compliance tracking mechanics
- Uses **mock data** to simulate realistic compliance scenarios (ISO 27001, NIS2, GDPR)
- In a production environment, compliance teams typically use specialized tools like Power BI, Tableau, ServiceNow GRC, or RSA Archer
- This project demonstrates **concepts and analytical approach**, not production-level code

**Skills Demonstrated:**
- Understanding of compliance frameworks (ISO 27001, NIS2, GDPR concepts)
- Data analysis and visualization principles
- Risk tracking and remediation monitoring
- Dashboard design for executive reporting
- Initiative and eagerness to learn security compliance domain

---

The dashboard provides visibility into compliance status across multiple regulatory frameworks, enabling teams to:
- Track compliance progress
- Identify high-risk and overdue items
- Monitor audit readiness
- Support data-driven decision-making

---

## 🎯 Key Features

### **1. Executive KPI Overview**
- Total Controls monitored
- Overall Compliance Rate (%)
- Audit Readiness Score (0-100)
- Overdue Items count

### **2. Compliance Status Visualization**
- **Pie Chart**: Distribution of Compliant, Partially Compliant, and Non-Compliant controls
- **Gauge Chart**: Overall audit readiness score with thresholds

### **3. Framework Breakdown**
- **Bar Chart**: Compliance status by framework (ISO 27001, NIS2, GDPR)
- Grouped view showing status distribution per framework

### **4. Risk Register & Remediation Tracking**
- **Interactive Table**: High-risk and overdue items
- Sortable and filterable columns
- Color-coded risk levels
- Days overdue calculation

---

## 🛠️ Technologies Used

- **Python 3.9+** - Core programming language
- **Plotly Dash** - Interactive web dashboard framework
- **Pandas** - Data manipulation and analysis
- **Plotly Express** - Data visualization
- **CSV** - Data storage format

---

## 📂 Project Structure

```
compliance-dashboard/
├── compliance_dashboard.py       # Main dashboard application
├── generate_compliance_data.py   # Mock data generator
├── compliance_data.csv           # Sample compliance data (31 controls)
├── requirements.txt              # Python dependencies
├── README.md                     # This file
└── screenshots/                  # Dashboard screenshots (optional)
```

---

## 🚀 Quick Start

### **1. Clone the Repository**

```bash
git clone https://github.com/ivanadjuricic/compliance-dashboard.git
cd compliance-dashboard
```

### **2. Install Dependencies**

```bash
pip install -r requirements.txt
```

### **3. Generate Sample Data** (Optional - already included)

```bash
python generate_compliance_data.py
```

### **4. Run the Dashboard**

```bash
python compliance_dashboard.py
```

### **5. Open in Browser**

Navigate to: **http://127.0.0.1:8050**

---

## 📊 Sample Data

The dashboard includes **31 compliance controls** across three frameworks:

| Framework | Controls | Description |
|-----------|----------|-------------|
| **ISO 27001** | 14 | Information security management standards |
| **NIS2** | 10 | Network and Information Security Directive |
| **GDPR** | 7 | General Data Protection Regulation |

**Status Distribution:**
- ✅ Compliant: ~65%
- ⚠️ Partially Compliant: ~20%
- ❌ Non-Compliant: ~15%

**Risk Levels:**
- 🔴 High
- 🟡 Medium
- 🟢 Low

---

## 🎨 Dashboard Sections

### **KPI Cards**
Displays high-level metrics at a glance:
- Total Controls
- Compliance Rate (%)
- Audit Readiness Score
- Overdue Items

### **Compliance Status Pie Chart**
Visual breakdown of compliant vs. non-compliant controls with:
- Color coding (Green/Yellow/Red)
- Percentage distribution
- Donut chart format

### **Audit Readiness Gauge**
Weighted score calculation based on:
- Compliant controls: 100 points
- Partially compliant: 50 points
- Non-compliant: 0 points

Threshold indicator at 80/100 for audit readiness.

### **Framework Compliance Bar Chart**
Grouped bar chart showing compliance status distribution across:
- ISO 27001
- NIS2
- GDPR

### **Risk Register Table**
Interactive table featuring:
- **Filtering**: By framework, status, risk level
- **Sorting**: Click column headers
- **Color coding**: High-risk items highlighted in red
- **Overdue tracking**: Automatic calculation of days overdue

---

## 💡 Use Cases

This dashboard supports:

✅ **Security Assurance Reviews** - Track compliance across group entities  
✅ **Audit Preparation** - Identify gaps before external audits  
✅ **Risk Management** - Prioritize remediation based on risk levels  
✅ **Stakeholder Reporting** - Present compliance status to leadership  
✅ **Remediation Tracking** - Monitor progress on open findings  

---

## 🔧 Customization

### **Add New Frameworks**

Edit `generate_compliance_data.py` to include additional controls:

```python
custom_controls = [
    "CUSTOM-001 - Custom Requirement",
    "CUSTOM-002 - Another Requirement"
]
```

### **Adjust Risk Weighting**

Modify the audit score calculation in `compliance_dashboard.py`:

```python
audit_score = (
    (compliant * 100) + 
    (partial * 60) +   # Increase partial weight
    (non_compliant * 0)
) / (total_controls * 100) * 100
```

### **Change Color Scheme**

Update the `COLORS` dictionary:

```python
COLORS = {
    'Compliant': '#your_color',
    'Partially Compliant': '#your_color',
    'Non-Compliant': '#your_color'
}
```

---

## 📈 Future Enhancements

Potential improvements for production use:

- [ ] Database integration (PostgreSQL/MySQL) instead of CSV
- [ ] User authentication and role-based access
- [ ] Export to PDF/Excel functionality
- [ ] Automated email alerts for overdue items
- [ ] Historical trend analysis (compliance over time)
- [ ] Integration with ticketing systems (Jira, ServiceNow)
- [ ] Multi-language support
- [ ] Real-time data refresh from APIs

---

## 🎓 What I Learned

Building this dashboard helped me develop:

- ✅ **Data Visualization**: Creating clear, executive-friendly dashboards
- ✅ **Compliance Understanding**: ISO 27001, NIS2, GDPR frameworks
- ✅ **Risk Management**: Prioritization and tracking methodologies
- ✅ **Python for Dashboards**: Plotly Dash, Pandas, data manipulation
- ✅ **Stakeholder Communication**: Presenting technical data in business context

---

## 📄 License

This project is for educational and portfolio demonstration purposes.

---

## 👤 Author

**Ivana Đuričić**  
Security Compliance Analyst | Data Analysis • Python • Risk Management  

📧 iva.djuricic@gmail.com  
🔗 [LinkedIn](https://www.linkedin.com/in/ivanadjuricicvisualdesign772025/)  
🔗 [GitHub](https://github.com/ivanadjuricic)

---

## 📝 Note

**About This Project:**

This dashboard was built as a **learning and demonstration tool** to understand compliance tracking workflows. It uses mock data and Python libraries to simulate what compliance monitoring looks like in practice.

**In Real Production Environments:**

Compliance teams typically use:
- **GRC Platforms**: ServiceNow GRC, RSA Archer, MetricStream
- **BI Tools**: Power BI, Tableau (drag-and-drop dashboards)
- **Audit Management Systems**: Integrated compliance tracking
- **Ticketing Systems**: Jira, ServiceNow for remediation tracking

**Data Sources in Production:**
- Compliance databases
- Risk registers
- Audit findings repositories
- Policy management systems
- Vulnerability scanners
- Access control systems

**Why I Built This:**

To prepare for the Junior Security Compliance Analyst role, I wanted to:
1. Understand what compliance tracking entails (controls, risks, remediation, audits)
2. Learn basic compliance frameworks (ISO 27001, NIS2, GDPR concepts)
3. Practice translating complex data into clear visualizations
4. Demonstrate initiative and analytical thinking

**Honest Assessment:**

On the job, I would learn and use the company's existing tools (likely Power BI, GRC platforms, or similar). This project shows I understand the **what** and **why** of compliance tracking—the specific **how** (which tools) I'm ready to learn through training and mentorship.

---

**Built for:** A1 Competence Delivery Center - Cyber Trust Team  
**Purpose:** Junior Security Compliance Analyst Application  
**Date:** February 2026
