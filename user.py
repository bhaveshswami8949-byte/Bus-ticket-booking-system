from flask import Blueprint, render_template, request, redirect, url_for
import uuid
import database as db

# Create a Blueprint for user routes
user_bp = Blueprint('user', __name__)

@user_bp.route('/')
def home():
    return render_template('index.html')

@user_bp.route('/search', methods=['GET', 'POST'])
def search_bus():
    if request.method == 'POST':
        source = request.form['source']
        destination = request.form['destination']
        date = request.form['date']
        
        # Filter buses from the central database
        available_buses = [b for b in db.buses_db if b['source'].lower() == source.lower() 
                           and b['destination'].lower() == destination.lower() 
                           and b['date'] == date]
        
        return render_template('search.html', buses=available_buses, searched=True)
    
    return render_template('search.html', buses=[], searched=False)

@user_bp.route('/book/<bus_id>', methods=['GET', 'POST'])
def book_ticket(bus_id):
    bus = next((b for b in db.buses_db if b['id'] == bus_id), None)
    if not bus:
        return "Bus not found!"

    if request.method == 'POST':
        name = request.form['name']
        phone = request.form['phone']
        seat = request.form['seat']
        
        ticket_number = "TKT" + str(uuid.uuid4())[:6].upper()
        
        booking = {
            "ticket_number": ticket_number,
            "bus_name": bus['name'],
            "passenger_name": name,
            "phone": phone,
            "seat": seat,
            "date": bus['date'],
            "fare": bus['fare']
        }
        db.bookings_db.append(booking)
        
        # url_for needs the blueprint name 'user.show_ticket'
        return redirect(url_for('user.show_ticket', ticket_number=ticket_number))
        
    return render_template('book.html', bus=bus)

@user_bp.route('/ticket/<ticket_number>')
def show_ticket(ticket_number):
    booking = next((b for b in db.bookings_db if b['ticket_number'] == ticket_number), None)
    if not booking:
        return "Ticket not found!"
    return render_template('ticket.html', booking=booking)