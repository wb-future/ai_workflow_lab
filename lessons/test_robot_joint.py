import unittest

# 被测试的类
class RobotJoint:
    def __init__(self, name, angle, max_angle):
        self.name = name
        self.angle = angle
        self.max_angle = max_angle

    def move_to(self, angle):
        if not 0 <= angle <= 180:
            raise ValueError("angle is invalid")
        self.angle = angle

def load_robot_config():
    print("读取机器人配置")
    return {
        "joint_count": 6,
        "max_angle": 180
    }


# 测试类
class TestRobotJoint(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.config = load_robot_config()
    
    def setUp(self):
        # self.config = load_robot_config()
        # print("加载模型成功")
        self.joint = RobotJoint("joint_1", 45, self.config["max_angle"])

    def test_initial_angle(self):
        self.assertEqual(self.joint.angle, 45)
    
    def test_move_to(self):
        self.joint.move_to(90)
        self.assertEqual(self.joint.angle, 90)

    def test_invalid_angle(self):
        with self.assertRaises(ValueError):
            self.joint.move_to(200)

    def test_robot_move_to_zero(self):
        self.joint.move_to(0)
        self.assertEqual(self.joint.angle, 0)

    @classmethod
    def tearDownClass(cls):
        print("资源清理完成")


if __name__ == "__main__":
    unittest.main()
