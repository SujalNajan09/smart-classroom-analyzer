# ⚡ Smart Classroom Electricity Consumption Analyzer
### EduPower – Track, Analyze & Reduce Your Campus Electricity Usage
 

## 📋 Project Overview

A full-stack web application for schools and colleges to:
- Create and manage classrooms, labs, and halls
- Add electrical devices with quantity and usage hours
- Calculate daily/monthly electricity consumption and bills
- View charts, comparisons, and smart energy-saving suggestions
- Generate monthly reports with alerts

---

## 🗂️ Folder Structure

```
smart_classroom/
│
├── app.py                  # Main Flask application (all routes)
├── database.db             # SQLite database (auto-created on first run)
├── devices.csv             # Standard device watt catalog
├── requirements.txt        # Python dependencies
├── README.md               # This file
│
├── utils/
│   ├── __init__.py
│   ├── db_setup.py         # Database init, schema, sample data
│   ├── calculator.py       # Electricity formulas (Pandas-powered)
│   └── charts.py           # Matplotlib chart generation
│
├── templates/
│   ├── base.html           # Base layout with sidebar navigation
│   ├── dashboard.html      # College-wide overview dashboard
│   ├── rooms.html          # Room list page
│   ├── add_room.html       # Add room form
│   ├── room_detail.html    # Room detail + device management
│   └── monthly_report.html # Printable monthly report
│
└── static/
    ├── css/
    │   └── style.css       # Complete dark-theme stylesheet
    ├── js/
    │   └── main.js         # Frontend interactivity
    └── charts/             # Auto-generated PNG charts (by Matplotlib)
```

---

## ⚡ Electricity Formula

```
Units (kWh) = (Watt × Hours × Quantity) / 1000

Monthly Bill (₹) = Units × Days_per_Month × Cost_per_Unit
                 = Units × 30 × ₹8
```

---

---

## 📊 Sample Devices in Catalog (devices.csv)

| Device      | Watt  |
|-------------|-------|
| Fan         | 70    |
| AC          | 1500  |
| Light       | 20    |
| LED Light   | 9     |
| PC          | 250   |
| Laptop      | 65    |
| Projector   | 300   |
| Smart Board | 150   |
| Router      | 15    |
| Printer     | 500   |
| Server      | 400   |
| CCTV Camera | 10    |

You can add more rows to `devices.csv` – they appear in the device dropdown automatically.

---

## 📱 Tech Stack

| Layer    | Technology |
|----------|------------|
| Backend  | Python 3, Flask |
| Database | SQLite3 |
| Analysis | Pandas |
| Charts   | Matplotlib |
| Frontend | HTML5, CSS3, JavaScript |
| Data     | CSV (device catalog) |

---

*EduPower – Smart Classroom Electricity Analyzer · Made with ⚡ Python & Flask*
