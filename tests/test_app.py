import unittest
from app import app
class Tests(unittest.TestCase):
 def setUp(self):app.config["TESTING"]=True;self.c=app.test_client()
 def test_home(self):self.assertEqual(self.c.get("/").status_code,200)
 def test_search(self):self.assertIn("alice",self.c.get("/search?q=alice").get_data(as_text=True))
 def test_profile(self):self.assertEqual(self.c.get("/profile?id=1").status_code,200)
if __name__=="__main__":unittest.main()
