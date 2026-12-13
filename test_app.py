import unittest

from app import Queue
class TestDemo(unittest.TestCase):
    def test_lifecycle(self):
        q=Queue(); self.assertTrue(q.create('1','Demo')); self.assertFalse(q.create('1','Duplicate')); self.assertFalse(q.finish('1','a')); self.assertTrue(q.claim('1','a')); self.assertFalse(q.claim('1','b')); self.assertFalse(q.finish('1','b')); self.assertTrue(q.finish('1','a')); self.assertEqual(q.summary(),{'closed':1})
