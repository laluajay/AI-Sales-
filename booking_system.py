import json
import os
from datetime import datetime

BOOKINGS_FILE = 'student_bookings.json'

class BookingSystem:
    def __init__(self):
        if not os.path.exists(BOOKINGS_FILE):
            with open(BOOKINGS_FILE, 'w') as f:
                json.dump([], f)

    def load_bookings(self):
        try:
            with open(BOOKINGS_FILE, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def save_booking(self, phone, course_name):
        bookings = self.load_bookings()
        new_booking = {
            "phone": phone,
            "course": course_name,
            "timestamp": datetime.now().isoformat()
        }
        bookings.append(new_booking)
        with open(BOOKINGS_FILE, 'w') as f:
            json.dump(bookings, f, indent=4)
        return True
