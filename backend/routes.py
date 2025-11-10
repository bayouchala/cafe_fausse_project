from flask import request, jsonify
from datetime import datetime
import re # For email validation
from models import Customer, Reservation # Import models, but not db here, pass it from app

def register_routes(app, db):
    """
    Registers all API routes for the Flask application.
    """

    @app.route('/')
    def index():
        """
        Root endpoint for basic API health check.
        """
        return jsonify({"message": "Welcome to the Café Fausse API!"})

    @app.route('/api/newsletter-signup', methods=['POST'])
    def newsletter_signup():
        """
        Handles newsletter subscription requests.
        FR-15: Provides a form for email signup that includes input validation for proper email format.
        FR-16: Ensure submitted emails are stored in a backend database for future marketing purposes.
        """
        data = request.get_json()
        email = data.get('email')

        if not email:
            return jsonify({"error": "Email is required"}), 400

        # Validate email format
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            return jsonify({"error": "Invalid email format"}), 400

        # Check if customer already exists (with newsletter signup)
        customer = Customer.query.filter_by(email=email).first()
        if customer:
            if customer.newsletter_signup:
                return jsonify({"message": "Email already subscribed to newsletter"}), 200
            else:
                # Update existing customer to subscribe to newsletter
                customer.newsletter_signup = True
                db.session.commit()
                return jsonify({"message": "Successfully subscribed to newsletter"}), 200

        # Create a new customer record with newsletter signup
        new_customer = Customer(email=email, newsletter_signup=True, name="Guest") # Name can be updated later
        db.session.add(new_customer)
        db.session.commit()
        return jsonify({"message": "Successfully subscribed to newsletter"}), 201

    @app.route('/api/reservations', methods=['POST'])
    def create_reservation():
        """
        Handles new table reservation requests.
        FR-6: Includes a form with various fields.
        FR-7: Validate that the selected time slot is available and valid.
        FR-8: Integrate with the back-end to assign a random table (from a total of 30) when a slot is available.
        FR-9: Display a success message on booking or an error message if the time slot is fully booked.
        FR-17: Develop a PostgreSQL database with Customers and Reservations tables.
        FR-18: Implement Flask-based logic to insert new customer records, check availability, assign table, return messages.
        """
        data = request.get_json()
        customer_name = data.get('customerName')
        email = data.get('email')
        phone_number = data.get('phoneNumber')
        time_slot_str = data.get('timeSlot')
        num_guests = data.get('numGuests')

        # Basic validation
        if not all([customer_name, email, time_slot_str, num_guests]):
            return jsonify({"error": "Missing required reservation fields"}), 400
        
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            return jsonify({"error": "Invalid email format"}), 400

        try:
            # Parse time_slot from string to datetime object
            # Assuming time_slot_str format like "YYYY-MM-DDTHH:MM" (e.g., 2023-10-27T19:00)
            reservation_time = datetime.fromisoformat(time_slot_str)
        except ValueError:
            return jsonify({"error": "Invalid time slot format. Use YYYY-MM-DDTHH:MM"}), 400

        # Ensure reservation is for a future date/time
        if reservation_time < datetime.now():
            return jsonify({"error": "Reservation time cannot be in the past"}), 400

        # Check table availability
        if not Reservation.is_time_slot_available(reservation_time):
            return jsonify({"message": "Sorry, that time slot is fully booked."}), 409 # Conflict

        # Assign a random table
        assigned_table = Reservation.assign_random_table(reservation_time)
        if assigned_table is None:
            return jsonify({"message": "Could not assign a table. Please try another time."}), 500 # Should not happen if is_time_slot_available passed

        # Find or create customer
        customer = Customer.query.filter_by(email=email).first()
        if not customer:
            customer = Customer(name=customer_name, email=email, phone_number=phone_number, newsletter_signup=False)
            db.session.add(customer)
            db.session.commit() # Commit to get customer.id for reservation

        # Create new reservation
        new_reservation = Reservation(
            customer_id=customer.id,
            time_slot=reservation_time,
            table_number=assigned_table
        )
        db.session.add(new_reservation)
        db.session.commit()

        return jsonify({
            "message": "Reservation successfully placed!",
            "reservation_id": new_reservation.id,
            "table_number": assigned_table,
            "time_slot": new_reservation.time_slot.isoformat()
        }), 201

    @app.route('/api/reservations/check-availability', methods=['GET'])
    def check_reservation_availability():
        """
        Allows checking if a specific time slot is available without making a reservation.
        """
        time_slot_str = request.args.get('timeSlot')

        if not time_slot_str:
            return jsonify({"error": "Time slot is required"}), 400

        try:
            reservation_time = datetime.fromisoformat(time_slot_str)
        except ValueError:
            return jsonify({"error": "Invalid time slot format. Use YYYY-MM-DDTHH:MM"}), 400

        is_available = Reservation.is_time_slot_available(reservation_time)
        return jsonify({"available": is_available}), 200

    # You could add more routes here, e.g., for admin functionalities
    # @app.route('/api/admin/reservations', methods=['GET'])
    # def get_all_reservations():
    #     ...S