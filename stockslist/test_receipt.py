from types import SimpleNamespace
from unittest.mock import patch

from django.test import RequestFactory, SimpleTestCase
from django.urls import reverse

from .views import purchaseSuccess


class ReceiptTests(SimpleTestCase):
    def setUp(self):
        self.request = RequestFactory().get("/purchaseSuccess/")
        self.request.user = SimpleNamespace(is_authenticated=True, username="test")
        self.request.session = {}

    def test_no_purchase(self):
        response = purchaseSuccess(self.request)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.url, reverse("stockslist:index"))

    @patch("stockslist.views.render")
    @patch("stockslist.views.get_object_or_404")
    def test_receipt_total(self, lookup, render):
        lookup.return_value.amount = 80
        purchase = {"brought_prize": 10, "quantity": 2}
        self.request.session["purchase_data"] = purchase
        purchaseSuccess(self.request)
        self.assertEqual(render.call_args.kwargs["context"]["data"]["total_cost"], 20)
        self.assertNotIn("total_cost", purchase)
