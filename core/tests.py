from django.test import TestCase
from django.urls import reverse
from .models import ContactMessage, Profile


class PortfolioTests(TestCase):
    def test_home_without_data(self):
        self.assertEqual(self.client.get(reverse("index")).status_code, 200)

    def test_home_with_profile_and_admin_button(self):
        Profile.objects.create(name="Ada Lovelace", headline="Engineer")
        r = self.client.get(reverse("index"))
        self.assertContains(r, "Ada Lovelace")
        self.assertContains(r, "/admin/")

    def test_contact_ajax_saves(self):
        r = self.client.post(reverse("contact"), {"name": "A", "email": "a@b.co", "message": "Hi"},
                             headers={"X-Requested-With": "XMLHttpRequest"})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_contact_invalid_and_honeypot(self):
        r = self.client.post(reverse("contact"), {"name": "A", "email": "bad", "message": ""},
                             headers={"X-Requested-With": "XMLHttpRequest"})
        self.assertEqual(r.status_code, 400)
        self.client.post(reverse("contact"), {"website": "spam", "name": "x", "email": "a@b.co", "message": "m"})
        self.assertEqual(ContactMessage.objects.count(), 0)
