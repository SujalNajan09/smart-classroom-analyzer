# ⚡ Smart Classroom Electricity Consumption Analyzer
### EduPower – Track, Analyze & Reduce Your Campus Electricity Usage

---
## cms in smart file
## venv\Scripts\activate
## python app.py
## http://127.0.0.1:5000 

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

## 🚀 Step-by-Step Setup Instructions

### Step 1: Install Python

Make sure Python 3.8 or higher is installed.

```bash
python --version
# Should show: Python 3.8.x or higher
```

Download Python from: https://www.python.org/downloads/

---

### Step 2: Extract the ZIP file

Unzip `smart_classroom.zip` to a folder of your choice.

```bash
unzip smart_classroom.zip
cd smart_classroom
```

---

### Step 3: Create a Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac / Linux
python3 -m venv venv
source venv/bin/activate
```

---

### Step 4: Install Required Packages

```bash
pip install -r requirements.txt
```

This installs:
- **Flask** – Web framework
- **pandas** – Data analysis
- **matplotlib** – Chart generation
- **Werkzeug** – Flask dependency

---

### Step 5: Run the Application

```bash
python app.py
```

You should see:
```
✅ Database initialized successfully.
✅ Sample data seeded successfully.
 * Running on http://127.0.0.1:5000
```

---

### Step 6: Open in Browser

Open your browser and go to:

```
http://localhost:5000
```

You will see the **EduPower Dashboard** with 3 sample rooms pre-loaded:
- Room 1104 (Classroom)
- Lab A201 (Computer Lab)
- Seminar Hall

---

## 🖥️ How to Use

### Dashboard (`/`)
- See total college electricity usage
- View room-wise comparison charts
- Check monthly bill distribution

### Rooms & Labs (`/rooms`)
- See all rooms in a table
- Delete rooms (with confirmation)

### Add Room (`/rooms/add`)
- Enter room name, type, and alert threshold
- Quick-fill examples available (Room 1104, Lab A201, etc.)

### Room Detail (`/room/<id>`)
- View installed devices with consumption breakdown
- **Add Device**: Select from catalog OR type custom device
  - Enter quantity and hours/day
  - Live preview shows calculated kWh and bill before saving
- View per-device pie chart and bar chart
- Read smart suggestions (AC, LED, sleep mode tips)
- Alert banner appears if room exceeds threshold

### Monthly Report (`/report`)
- Full room-wise breakdown for current month
- Printable (click Print Report button)
- Automatically saved snapshot to database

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

## ⚙️ Configuration

Edit `utils/calculator.py` to change:
- `COST_PER_UNIT = 8.0`  → Change electricity rate (₹/kWh)
- `DAYS_PER_MONTH = 30`  → Change billing period

Edit room threshold in the **Add Room** form or directly in the database.

---

## 🛠️ Troubleshooting

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| Charts not loading | Check `static/charts/` folder exists; refresh page |
| Port 5000 in use | Change `port=5000` to `port=5001` in `app.py` |
| Database errors | Delete `database.db` and restart app |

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

## 👨‍💻 Built for Beginners

Every file is commented line-by-line. Start reading:
1. `utils/db_setup.py` – database schema
2. `utils/calculator.py` – electricity math
3. `app.py` – Flask routes
4. `templates/` – HTML pages

---

*EduPower – Smart Classroom Electricity Analyzer · Made with ⚡ Python & Flask*
