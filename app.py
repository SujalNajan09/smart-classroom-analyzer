# app.py – Smart Classroom Electricity Consumption Analyzer
# Main Flask application file

import os
import json
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify

# Internal utilities
from utils.db_setup  import get_db, init_db, seed_sample_data
from utils.calculator import (analyze_room, generate_suggestions,
                               college_summary, load_device_catalog,
                               COST_PER_UNIT, DAYS_PER_MONTH)
from utils.charts import (room_pie_chart, room_bar_chart,
                           college_comparison_chart, monthly_trend_chart,
                           bill_donut_chart)

# ── App setup ────────────────────────────────────────────────────────────────
app = Flask(__name__)
app.secret_key = 'smart_classroom_secret_2024'

BASE_DIR    = os.path.dirname(os.path.abspath(__file__))
CSV_PATH    = os.path.join(BASE_DIR, 'devices.csv')
CHARTS_DIR  = os.path.join(BASE_DIR, 'static', 'charts')
os.makedirs(CHARTS_DIR, exist_ok=True)

# ── Initialize DB on startup ─────────────────────────────────────────────────
with app.app_context():
    init_db()
    seed_sample_data()


# ════════════════════════════════════════════════════════════════════════════
# HELPER
# ════════════════════════════════════════════════════════════════════════════

def fetch_room_analysis(room_id: int) -> dict:
    """Fetch devices for a room and return full analysis dict."""
    conn = get_db()
    devices = conn.execute(
        "SELECT * FROM room_devices WHERE room_id = ?", (room_id,)
    ).fetchall()
    conn.close()
    return analyze_room([dict(d) for d in devices])


# ════════════════════════════════════════════════════════════════════════════
# DASHBOARD
# ════════════════════════════════════════════════════════════════════════════

@app.route('/')
def dashboard():
    """Main dashboard – college-wide overview with charts."""
    conn = get_db()
    rooms = conn.execute("SELECT * FROM rooms ORDER BY id").fetchall()
    conn.close()

    room_data    = []
    room_names   = []
    monthly_list = []
    bill_list    = []

    for room in rooms:
        analysis = fetch_room_analysis(room['id'])
        alert = analysis['total_monthly_units'] > room['threshold']
        room_data.append({
            'room':     dict(room),
            'analysis': analysis,
            'alert':    alert,
        })
        room_names.append(room['name'])
        monthly_list.append(analysis['total_monthly_units'])
        bill_list.append(analysis['total_monthly_bill'])

    summary = college_summary([r['analysis'] for r in room_data])

    # Generate dashboard charts
    if room_names:
        college_comparison_chart(room_names, monthly_list, 'college_comparison.png')
        monthly_trend_chart(room_names, monthly_list, 'monthly_trend.png')
        bill_donut_chart(room_names, bill_list, 'bill_donut.png')

    return render_template('dashboard.html',
                           room_data=room_data,
                           summary=summary,
                           now=datetime.now())


# ════════════════════════════════════════════════════════════════════════════
# ROOMS – CRUD
# ════════════════════════════════════════════════════════════════════════════

@app.route('/rooms')
def rooms():
    """List all rooms."""
    conn  = get_db()
    rooms = conn.execute("SELECT * FROM rooms ORDER BY id").fetchall()
    conn.close()
    return render_template('rooms.html', rooms=rooms)


@app.route('/rooms/add', methods=['GET', 'POST'])
def add_room():
    """Add a new room/lab."""
    if request.method == 'POST':
        name       = request.form.get('name', '').strip()
        room_type  = request.form.get('room_type', 'Classroom')
        threshold  = float(request.form.get('threshold', 50))

        if not name:
            flash('Room name is required!', 'danger')
            return redirect(url_for('add_room'))

        conn = get_db()
        try:
            conn.execute(
                "INSERT INTO rooms (name, room_type, threshold) VALUES (?,?,?)",
                (name, room_type, threshold)
            )
            conn.commit()
            flash(f'Room "{name}" created successfully!', 'success')
        except Exception as e:
            flash(f'Error: Room name already exists.', 'danger')
        finally:
            conn.close()
        return redirect(url_for('rooms'))

    return render_template('add_room.html')


@app.route('/rooms/delete/<int:room_id>', methods=['POST'])
def delete_room(room_id):
    """Delete a room and all its devices."""
    conn = get_db()
    conn.execute("DELETE FROM rooms WHERE id = ?", (room_id,))
    conn.commit()
    conn.close()
    flash('Room deleted successfully.', 'info')
    return redirect(url_for('rooms'))


# ════════════════════════════════════════════════════════════════════════════
# ROOM DETAIL & DEVICES
# ════════════════════════════════════════════════════════════════════════════

@app.route('/room/<int:room_id>')
def room_detail(room_id):
    """Detailed view for a single room – devices, analysis, charts."""
    conn = get_db()
    room    = conn.execute("SELECT * FROM rooms WHERE id = ?", (room_id,)).fetchone()
    devices = conn.execute(
        "SELECT * FROM room_devices WHERE room_id = ? ORDER BY id", (room_id,)
    ).fetchall()
    conn.close()

    if not room:
        flash('Room not found!', 'danger')
        return redirect(url_for('rooms'))

    analysis    = analyze_room([dict(d) for d in devices])
    suggestions = generate_suggestions(analysis)
    catalog     = load_device_catalog(CSV_PATH)
    alert       = analysis['total_monthly_units'] > room['threshold']

    # Generate room-specific charts
    pie_file = bar_file = ''
    if analysis['devices_detail']:
        pie_file = room_pie_chart(analysis['devices_detail'], room['name'],
                                  f'room_{room_id}_pie.png')
        bar_file = room_bar_chart(analysis['devices_detail'], room['name'],
                                  f'room_{room_id}_bar.png')

    return render_template('room_detail.html',
                           room=dict(room),
                           devices=[dict(d) for d in devices],
                           analysis=analysis,
                           suggestions=suggestions,
                           catalog=catalog,
                           alert=alert,
                           pie_file=pie_file,
                           bar_file=bar_file,
                           cost_per_unit=COST_PER_UNIT)


@app.route('/room/<int:room_id>/add_device', methods=['POST'])
def add_device(room_id):
    """Add a device to a room."""
    device_name = request.form.get('device_name', '').strip()
    watt        = float(request.form.get('watt', 0))
    quantity    = int(request.form.get('quantity', 1))
    hours       = float(request.form.get('hours_per_day', 8))

    if not device_name or watt <= 0:
        flash('Valid device name and watt value required.', 'danger')
        return redirect(url_for('room_detail', room_id=room_id))

    conn = get_db()
    conn.execute(
        "INSERT INTO room_devices (room_id, device_name, watt, quantity, hours_per_day) VALUES (?,?,?,?,?)",
        (room_id, device_name, watt, quantity, hours)
    )
    conn.commit()
    conn.close()
    flash(f'Device "{device_name}" added successfully!', 'success')
    return redirect(url_for('room_detail', room_id=room_id))


@app.route('/device/delete/<int:device_id>', methods=['POST'])
def delete_device(device_id):
    """Delete a device from a room."""
    conn = get_db()
    device = conn.execute("SELECT room_id FROM room_devices WHERE id = ?", (device_id,)).fetchone()
    room_id = device['room_id'] if device else None
    conn.execute("DELETE FROM room_devices WHERE id = ?", (device_id,))
    conn.commit()
    conn.close()
    flash('Device removed.', 'info')
    return redirect(url_for('room_detail', room_id=room_id))


# ════════════════════════════════════════════════════════════════════════════
# MONTHLY REPORT
# ════════════════════════════════════════════════════════════════════════════

@app.route('/report')
def monthly_report():
    """Generate and display monthly electricity report for all rooms."""
    conn  = get_db()
    rooms = conn.execute("SELECT * FROM rooms ORDER BY id").fetchall()
    conn.close()

    report_data = []
    for room in rooms:
        analysis = fetch_room_analysis(room['id'])
        report_data.append({
            'room':     dict(room),
            'analysis': analysis,
        })

    # Save snapshot to DB
    conn     = get_db()
    month_str = datetime.now().strftime('%Y-%m')
    for r in report_data:
        conn.execute(
            '''INSERT INTO monthly_reports (room_id, report_month, total_units, total_bill, top_device)
               VALUES (?,?,?,?,?)''',
            (r['room']['id'], month_str,
             r['analysis']['total_monthly_units'],
             r['analysis']['total_monthly_bill'],
             r['analysis']['top_device'])
        )
    conn.commit()
    conn.close()

    total_units = round(sum(r['analysis']['total_monthly_units'] for r in report_data), 2)
    total_bill  = round(sum(r['analysis']['total_monthly_bill']  for r in report_data), 2)

    return render_template('monthly_report.html',
                           report_data=report_data,
                           total_units=total_units,
                           total_bill=total_bill,
                           month=datetime.now().strftime('%B %Y'),
                           cost_per_unit=COST_PER_UNIT)


# ════════════════════════════════════════════════════════════════════════════
# API – JSON endpoints for AJAX / JS charts
# ════════════════════════════════════════════════════════════════════════════

@app.route('/api/room/<int:room_id>/data')
def api_room_data(room_id):
    """Return room analysis as JSON (for dynamic chart updates)."""
    conn = get_db()
    devices = conn.execute(
        "SELECT * FROM room_devices WHERE room_id = ?", (room_id,)
    ).fetchall()
    conn.close()
    analysis = analyze_room([dict(d) for d in devices])
    return jsonify({
        'total_daily_units':   analysis['total_daily_units'],
        'total_monthly_units': analysis['total_monthly_units'],
        'total_daily_bill':    analysis['total_daily_bill'],
        'total_monthly_bill':  analysis['total_monthly_bill'],
        'top_device':          analysis['top_device'],
        'devices':             analysis['devices_detail'],
    })


@app.route('/api/device_watt')
def api_device_watt():
    """Return watt value for a device name from CSV."""
    device_name = request.args.get('name', '')
    catalog     = load_device_catalog(CSV_PATH)
    for item in catalog:
        if item['Device'].lower() == device_name.lower():
            return jsonify({'watt': item['Watt']})
    return jsonify({'watt': ''})


# ════════════════════════════════════════════════════════════════════════════
# RUN
# ════════════════════════════════════════════════════════════════════════════

if __name__ == '__main__':
    app.run(debug=True, port=5000)
