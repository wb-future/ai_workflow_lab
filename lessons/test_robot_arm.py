import unittest
from lessons.day10 import RobotArm 


class TestRobotArm(unittest.TestCase):
    
    def setUp(self):
        self.arm = RobotArm("demo_arm", [["joint_1", 45.0]])

    def test_initial_joint(self):
        self.assertEqual(len(self.arm.joints), 1)
        self.assertEqual(self.arm.joints[0].name, "joint_1")
        self.assertAlmostEqual(self.arm.joints[0].angle, 45.0)

    def test_move_joint(self):
        self.arm.move_joint("joint_1", 90.0)
        self.assertAlmostEqual(self.arm.joints[0].angle, 90.0)

    def test_add_joint(self):
        self.arm.add_joint("joint_2", 30.0)
        self.assertEqual(len(self.arm.joints), 2)
        self.assertEqual(self.arm.joints[1].name, "joint_2")
        self.assertEqual(self.arm.joints[1].angle, 30.0)

if __name__ == "__main__":
    unittest.main()
