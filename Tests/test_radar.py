import unittest
from Tools.radar import Scan,decode,demo

class RadarTests(unittest.TestCase):
    def test_frames(self):
        data=list(demo())
        self.assertEqual(len([decode(x) for x in data]),51)
        for line in [b'',b'E1,4*00',data[0].replace(b'E1',b'E2'),data[0]+b'0']:
            with self.assertRaises(ValueError):decode(line)

    def test_return_sweep_clears_old_range(self):
        view=Scan()
        for line in demo():view.accept(*decode(line))
        self.assertEqual(len(view.ranges),51)
        view.accept(51,14000,162,0)
        self.assertNotIn(162,view.ranges)
        self.assertIn(165,view.ranges)

    def test_discontinuity(self):
        view=Scan()
        view.accept(65535,2**32-20,15,400)
        view.accept(0,240,18,300)
        self.assertEqual(len(view.ranges),2)
        view.accept(3,1020,27,800)
        self.assertEqual(view.ranges,{27:800})
        view.accept(4,5000,30,650)
        self.assertEqual(view.ranges,{30:650})
