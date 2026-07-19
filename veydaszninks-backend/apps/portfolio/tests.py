from django.test import TestCase
from .models import PortfolioItem

class PortfolioItemModelTest(TestCase):

    def setUp(self):
        PortfolioItem.objects.create(title="Test Tattoo", description="A beautiful tattoo design", artist="Artist Name")

    def test_portfolio_item_creation(self):
        item = PortfolioItem.objects.get(title="Test Tattoo")
        self.assertEqual(item.description, "A beautiful tattoo design")
        self.assertEqual(item.artist, "Artist Name")