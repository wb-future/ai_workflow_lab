class TemperatureSensor:
    def __init__(self, name, temperature):
        self.name = name
        self.temperature = temperature

    def show_info(self):
        print(self.name, self.temperature)


class RobotJoint:
    UNIT = "deg"

    def __init__(self, name, angle):
        self.name = name
        self.angle = angle

    def move_to(self, angle):
        self.angle = angle
    
    def show_info(self):
        print(self.name, self.angle)


class SafeRobotJoint(RobotJoint):
    def __init__(self, name, angle):
        assert 0 <= angle <= 180, "angle is invalid"
        super().__init__(name, angle)

    def show_info(self):
        super().show_info()
        print("运行模式，安全模式")


class RobotArm:
    def __init__(self, name, joints):
        self.name = name
        self.joints = [RobotJoint(joint, angle) for joint, angle in joints]

    def show_info(self):
        print(self.name)
        for joint in self.joints:
            joint.show_info()

    def move_joint(self, name, angle):
        found = False
        for joint in self.joints:
            if name == joint.name:
                joint.move_to(angle)
                found = True
                break
        if not found:
            print("未找到关节")

    def add_joint(self, name, angle):
        joint = RobotJoint(name, angle)
        self.joints.append(joint)


def display_joint(joint):
    joint.show_info()


def display_all(devices):
    for device in devices:
        display_joint(device)


def main():
    # joint_angle = float(input("请输入角度："))

    # assert joint_angle >= 0, "angle is too small"
    # assert joint_angle <= 180, "angle is too big"

    # print("Angle check passed")


    # joint = RobotJoint("joint_1", 10.0)

    # print(joint.name)
    # print(joint.angle)

    # joint.move_to(45.0)
    # joint.show_info()


    # joint_configs = [
    #     ["joint_1", 0.0],
    #     ["joint_2", 15.0],
    #     ["joint_3", 30.0],
    #     ["joint_4", 45.0],
    #     ["joint_5", 60.0],
    #     ["joint_6", 90.0]
    # ]
    
    # arm = RobotArm("demo_arm", joint_configs)

    # arm.show_info()

    # arm.add_joint("joint_7", 105.0)

    # arm.move_joint("joint_3", 75.0)

    # arm.move_joint("joint99", 0)

    # arm.show_info()

    # joint_1 = SafeRobotJoint("joint_safe_1", 45.0)

    # joint_1.show_info()

    # joint_2 = SafeRobotJoint("joint_safe_2", -5.0)

    # joint_3 = SafeRobotJoint("joint_safe_3", 190.0)

    # joint_1 = RobotJoint("joint_1", 45.0)
    # joint_2 = SafeRobotJoint("joint_2", 90.0)
    # sensor = TemperatureSensor("temp_sensor_1", 35.0)

    # display_joint(joint_1)
    # display_joint(joint_2)
    # display_joint(sensor)


    joint_1 = RobotJoint("joint_1", 45.0)
    joint_2 = RobotJoint("joint_2", 90.0)
    joint_3 = SafeRobotJoint("joint_3", 120.0)
    temp_sensor_1 = TemperatureSensor("temp_sensor_1", 35.0)

    devices = [joint_1, joint_2, joint_3, temp_sensor_1]

    display_all(devices)


if __name__ == "__main__":
    main()