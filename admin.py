from flask import Blueprint, render_template, request
import database as db

# Create a Blueprint for admin routes
admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/admin', methods=['GET', 'POST'])
def admin_dashboard():
    error = None
    if request.method == 'POST':
        if request.form['username'] == 'admin' and request.form['password'] == '123':
            new_bus = {
                "id": "B" + str(len(db.buses_db) + 1),
                "name": request.form['bus_name'],
                "source": request.form['source'],
                "destination": request.form['destination'],
                "date": request.form['date'],
                "seats": int(request.form['seats']),
                "fare": float(request.form['fare'])
            }
            db.buses_db.append(new_bus)
        else:
            error = "Invalid Credentials. Use admin / 123"
            
    return render_template('admin.html', buses=db.buses_db, bookings=db.bookings_db, error=error)