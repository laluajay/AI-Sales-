import unittest
import json
import os
from booking_system import BookingSystem
from knowledge_base import get_response
import course_booking

class TestAI_CALL(unittest.TestCase):
    def setUp(self):
        # Setup temporary booking file for tests
        self.test_file = "test_bookings.json"
        import booking_system
        booking_system.BOOKINGS_FILE = self.test_file
        self.bs = BookingSystem()
        
    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_knowledge_base(self):
        resp = get_response("tell me about python")
        self.assertIn("Python Masterclass", resp)
        
        resp_web = get_response("web dev")
        self.assertIn("Web Development Bootcamp", resp_web)

    def test_course_validation(self):
        self.assertTrue(course_booking.is_valid_course("python"))
        self.assertFalse(course_booking.is_valid_course("java"))
        self.assertEqual(course_booking.get_course_name("ai"), "AI and Machine Learning")

    def test_booking_system(self):
        self.bs.save_booking("+1234567890", "Python Masterclass")
        bookings = self.bs.load_bookings()
        self.assertEqual(len(bookings), 1)
        self.assertEqual(bookings[0]["phone"], "+1234567890")
        self.assertEqual(bookings[0]["course"], "Python Masterclass")

if __name__ == '__main__':
    unittest.main()
