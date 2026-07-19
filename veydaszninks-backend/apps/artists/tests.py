from django.test import TestCase
from .models import Artist

class ArtistModelTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        Artist.objects.create(name="Test Artist", bio="This is a test bio.")

    def test_artist_name(self):
        artist = Artist.objects.get(id=1)
        self.assertEqual(artist.name, "Test Artist")

    def test_artist_bio(self):
        artist = Artist.objects.get(id=1)
        self.assertEqual(artist.bio, "This is a test bio.")