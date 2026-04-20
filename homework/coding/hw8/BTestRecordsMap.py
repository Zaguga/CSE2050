from BRecordsMap import LocalRecord, RecordsMap
import unittest 

class TestLocalRecord(unittest.TestCase):#all tests passed
    def test_init(self):
        """tests each variable is assigned correctly"""
        local1 = LocalRecord((41.8067, -72.2522), 10, 5)
        self.assertEqual(local1.pos, (42, -72))
        self.assertEqual(local1.max, 10)
        self.assertEqual(local1.min, 5)

    def test_hash(self):
        """tests same hash, tests different hash, tests int is returned by hash"""
        local1 = LocalRecord((41.8067, -72.2522), 10, 5)
        local2 = LocalRecord((41.8097, -72.1473), 10, 5)
        self.assertEqual(hash(local1), hash(local2))
        self.assertNotEqual(hash((41.8067, -72.2522)), hash((41.3005, -72.4533)))
        self.assertIsInstance(hash((0, 0)), int)

    def test_eq(self):
        """tests same position are equal and different are not equal"""
        local2 = LocalRecord((41.8067, -72.2522), 15, 4)
        local3 = LocalRecord((41.3005, -72.4533), 10, 5)
        local4 = LocalRecord((41.8067, -72.2522), 20, 3)
        self.assertTrue(local2 == local4)
        self.assertFalse(local2 == local3)

    def test_add_report(self):
        """tests adding a report updates max and min correctly"""
        local1 = LocalRecord((41.8067, -72.2522), 10, 5)
        local1.add_report(15)
        self.assertEqual(local1.max, 15)
        local1.add_report(3)
        self.assertEqual(local1.min, 3)


class TestRecordsMap(unittest.TestCase):
    def test_add_one_report(self):
        """ADD DOCSTRING. Remember to test len, get, contains, and add_report"""
        rm = RecordsMap()
        rm.add_report((41.8067, -72.2522), 25)
        self.assertEqual(len(rm), 1)
        self.assertIn((42, -72), rm)
        self.assertEqual(rm[(42, -72)], (25, 25))

    def test_add_many_reports(self):
        """ADD DOCSTRING. Remember to test len, get, contains, and add_report"""
        rm = RecordsMap()
        rm.add_report((41.8067, -72.2522), 25)#42, -72
        rm.add_report((41.1097, -72.1473), 30)#41, -72
        rm.add_report((41.8067, -72.2522), 20)#42, -72
        self.assertEqual(len(rm), 2)
        self.assertIn((42, -72), rm)
        self.assertIn((41, -72), rm)
        self.assertEqual(rm[(42, -72)], (25, 20))
        self.assertEqual(rm[(41, -72)], (30, 30))

unittest.main()