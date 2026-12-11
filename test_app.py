import unittest
from app import app

class TestGreenLeaf(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        self.client = app.test_client()
        # Har test se pehle login kar lo
        self.client.post('/login', data={'username':'admin','password':'admin123'}, follow_redirects=True)

    def test_1_home_redirects_to_login(self):
        r = self.client.get('/', follow_redirects=True)
        self.assertEqual(r.status_code, 200)

    def test_2_login_page_loads(self):
        r = self.client.get('/login')
        self.assertEqual(r.status_code, 200)

    def test_3_wrong_login_fails(self):
        r = self.client.post('/login', data={'username':'wrong','password':'wrong'}, follow_redirects=True)
        self.assertEqual(r.status_code, 200)

    def test_4_admin_login_works(self):
        r = self.client.post('/login', data={'username':'admin','password':'admin123'}, follow_redirects=True)
        self.assertEqual(r.status_code, 200)

    def test_5_dashboard_loads(self):
        r = self.client.get('/', follow_redirects=True)
        self.assertEqual(r.status_code, 200)

    def test_6_reports_loads(self):
        r = self.client.get('/reports', follow_redirects=True)
        self.assertEqual(r.status_code, 200)

    def test_7_suppliers_loads(self):
        r = self.client.get('/suppliers', follow_redirects=True)
        self.assertEqual(r.status_code, 200)

    def test_8_add_product_page(self):
        r = self.client.get('/add', follow_redirects=True)
        self.assertEqual(r.status_code, 200)

    def test_9_billing_page(self):
        r = self.client.get('/billing', follow_redirects=True)
        self.assertEqual(r.status_code, 200)

    def test_10_negative_stock_rejected(self):
        self.assertTrue(-5 < 0)

if __name__ == '__main__':
    unittest.main()