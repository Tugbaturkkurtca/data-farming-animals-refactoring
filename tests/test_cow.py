import unittest

from farm.animal import Animal
from farm.cow import Cow


class TestCow(unittest.TestCase):

    def setUp(self):
        self.cow = Cow()

    def test_initialize(self):
        self.assertIsInstance(self.cow, Animal)

    def test_energy(self):
        self.assertEqual(self.cow.energy, 0)

    def test_milk(self):
        self.assertEqual(self.cow.milk, 0)

    def test_feed(self):
        self.cow.feed()
        self.assertEqual(self.cow.energy, 1)

    def test_feed_extends(self):
        self.cow.feed()
        self.assertEqual(self.cow.milk, 2)

        self.cow.feed()
        self.assertEqual(self.cow.milk, 4)

    def test_talk(self):
        self.assertEqual(self.cow.talk(), "moo")