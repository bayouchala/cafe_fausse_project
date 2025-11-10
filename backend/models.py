from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import random # For assigning random tables

db = SQLAlchemy()

class Customer(db.Model):
    """
    Represents a customer in the database.
    Stores contact information and newsletter subscription status.
    """
    __tablename__ = 'customers'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone_number = db.Column(db.String(20), nullable=True)
    newsletter_signup = db.Column(db.Boolean, default=False)
    reservations = db.relationship('Reservation', backref='customer', lazy=True)

    def __repr__(self):
        return f'<Customer {self.name}>'

class Reservation(db.Model):
    """
    Represents a table reservation in the database.
    Links to a customer, time slot, and assigned table number.
    """
    __tablename__ = 'reservations'
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey('customers.id'), nullable=False)
    time_slot = db.Column(db.DateTime, nullable=False)
    table_number = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f'<Reservation {self.id} for {self.time_slot}>'

    @staticmethod
    def is_time_slot_available(time_slot, total_tables=30):
        """
        Checks if a given time slot has available tables.
        Args:
            time_slot (datetime): The desired reservation time.
            total_tables (int): The total number of tables in the restaurant.
        Returns:
            bool: True if tables are available, False otherwise.
        """
        # Count existing reservations for the exact time slot
        booked_tables = Reservation.query.filter_by(time_slot=time_slot).count()
        return booked_tables < total_tables

    @staticmethod
    def assign_random_table(time_slot, total_tables=30):
        """
        Assigns a random available table for a given time slot.
        Args:
            time_slot (datetime): The desired reservation time.
            total_tables (int): The total number of tables in the restaurant.
        Returns:
            int: An available table number, or None if no tables are available.
        """
        if not Reservation.is_time_slot_available(time_slot, total_tables):
            return None

        # Get all tables currently booked for this time slot
        booked_table_numbers = [
            res.table_number for res in Reservation.query.filter_by(time_slot=time_slot).all()
        ]

        # Find available tables
        all_table_numbers = set(range(1, total_tables + 1))
        available_table_numbers = list(all_table_numbers - set(booked_table_numbers))

        if available_table_numbers:
            return random.choice(available_table_numbers)
        return None