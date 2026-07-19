from django.test import TestCase
from .models import Booking

class BookingModelTest(TestCase):

    def setUp(self):
        self.booking = Booking.objects.create(
            client_name="John Doe",
            tattoo_design="Dragon",
            appointment_date="2023-10-01",
            deposit_amount=50.00
        )

    def test_booking_creation(self):
        self.assertEqual(self.booking.client_name, "John Doe")
        self.assertEqual(self.booking.tattoo_design, "Dragon")
        self.assertEqual(str(self.booking.appointment_date), "2023-10-01")
        self.assertEqual(self.booking.deposit_amount, 50.00)

    def test_booking_str(self):
        self.assertEqual(str(self.booking), "John Doe - Dragon")