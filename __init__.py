import requests
BASE = "https://api.cedapay.com/functions/v1"
class Cedapay:
    def __init__(self, secret_key, base_url=BASE):
        if not secret_key: raise ValueError("Cedapay secret key required")
        self.key, self.base = secret_key, base_url
    def _req(self, method, path, json=None, params=None):
        r = requests.request(method, f"{self.base}/{path}", json=json, params=params, headers={"x-api-key": self.key}, timeout=30)
        r.raise_for_status(); return r.json()
    def create_payment(self, **params):
        """Store the returned top-level `id`."""
        return self._req("POST", "create-payment", json=params)
    def get_payment(self, payment_id):
        return self._req("GET", "get-payment-status", params={"payment_id": payment_id})
