from pathlib import Path
import csv
from day09_exception_practice import classify_angle

def main():
    # path = Path("data/robot/joint.csv")

    # print(path.name)
    # print(path.stem)
    # print(path.suffix)
    # print(path.parent)
    # print(path.parent.parent)
    # a = Path("data")
    # b = "robot"
    # c = "joint.csv"
    # print(a / b / c)
    # print(path.resolve())


    # file_path = Path("lessons/day09.py")
    # dir_path = Path("lessons")
    # missing_path = Path("data/not_exist.csv")

    # print(file_path.exists())
    # print(file_path.is_file())
    # print(file_path.is_dir())
    # print(dir_path.exists())
    # print(dir_path.is_file())
    # print(dir_path.is_dir())
    # print(missing_path.exists())
    # print(file_path.is_absolute())
    # file_path_abs = file_path.resolve()
    # print(file_path_abs.exists())


    # with open("lessons/day08_robot_utils.py", "r", encoding = "utf-8") as f:
    #     content = f.read()
    # print(content)
    # print(type(content))


    # with open("lessons/day08_robot_utils.py", "r", encoding = "utf-8") as f:
    #     line1 = f.readline()
    #     line2 = f.readline()
    #     line3 = f.readline()

    # print(line1, type(line1))
    # print(line2, type(line2))
    # print(line3, type(line3))
    

    # with open("lessons/day08_robot_utils.py", "r", encoding = "utf-8") as f:
    #     lines = f.readlines()

    # print(lines)
    # print(type(lines))
    # print(len(lines))
    # for line in lines:
    #     print(line)


    # with open("data/day09_robot_log.txt", "w", encoding = "utf-8") as f:
    #     print(f.write("joint_1,30.5\n"))
    #     print(f.write("joint_2,45.0\n"))

    # with open("data/day09_robot_log.txt", "a") as f:
    #     print(f.writelines([
    #         "joint_3,60.0\n",
    #         "joint_4,90.0"
    #         ]))

    # with open("data/day09_robot_log.txt", "r") as f:
    #     print(f.read())


    # with open("data/day09_robot_log.txt", "r") as f:
    #     position1 = f.tell()
    #     part1 = f.read(7)
    #     position2 = f.tell()
    #     part2 = f.read(5)
    #     position3 = f.tell()
    #     f.seek(0)
    #     position4 = f.tell()
    #     part3 = f.read(7)

    # print(position1)
    # print(part1)
    # print(position2)
    # print(part2)
    # print(position3)
    # print(position4)
    # print(part3)


    # with open("data/joint_data.csv", "w", newline = '', encoding = "utf-8") as f:
    #     writer = csv.writer(f)
    #     writer.writerow(["joint", "angle"])
    #     writer.writerows([["joint_1", 30.5], ["joint_2", 45.0], ["joint_3", 60.0], ["joint_4", 90.0]])
        
    # with open("data/joint_data.csv", "r", newline = '', encoding = "utf-8") as f:
    #     reader = csv.reader(f)
    #     header = next(reader)

    #     for row in reader:
    #         print(row)
    #         angle = float(row[1])
    #         print(type(angle))
    #         print(f"{row[0]}的角度是：{angle}")
    

    # with open("data/joint_data.csv", "r", newline = '', encoding = "utf-8") as f:
    #     reader = csv.DictReader(f)
    #     for row in reader:
    #         angle = float(row["angle"])
    #         print(type(angle))
    #         print(row["joint"], angle)


    # with open("data/joint_data.csv", "w", newline = "", encoding = "utf-8") as f:
    #     writer = csv.DictWriter(f, fieldnames = ["joint", "angle"])
    #     writer.writeheader()
    #     writer.writerow({"joint": "joint_1", "angle": 30.5})
    #     writer.writerows([{"joint": "joint_2", "angle" : 45.0},
    #     {"joint": "joint_3", "angle": 60.0},
    #     {"joint": "joint_4", "angle": 90.0}])

    # with open("data/joint_data.csv", "r", newline = "", encoding = "utf-8") as f:
    #     reader = csv.DictReader(f)
    #     for row in reader:
    #         angle = float(row["angle"])
    #         print(f"{row["joint"]}的角度为：{row["angle"]}")
    #         print(row)


    # sum = 0
    # len = 0

    # with open("data/joint_data.csv", "r", newline = "", encoding = "utf-8") as f:
    #     reader = csv.DictReader(f)
        
    #     for row in reader:
    #         angle = float(row["angle"])
    #         sum = sum + angle
    #         len = len + 1

    #     angle_ave = sum / len

    #     print(len)
    #     print(sum)
    #     print(angle_ave)

    # with open("data/joint_summary.csv", "w", newline = "", encoding = "utf-8") as f:
    #     writer = csv.DictWriter(f, fieldnames = ["joint_count", "total_angle", "average_angle"])

    #     writer.writeheader()

    #     writer.writerow({"joint_count":len, "total_angle":sum, "average_angle":angle_ave})

    # with open("data/joint_summary.csv", "r", newline = "", encoding = "utf-8") as f:
    #     reader = csv.DictReader(f)

    #     for row in reader:
    #         print(row)


    with open("data/joint_test_data.csv", "r", newline = "", encoding = "utf-8") as f:
        reader = csv.DictReader(f)

        valid_count = 0
        range_error_count = 0
        format_error_count = 0
        missing_count = 0

        valid_angles = []
        
        for row in reader:
            # print(row[joint])
            cls_result, angle = classify_angle(row["angle"])
            if cls_result == "有效数据":
                valid_count += 1
                valid_angles.append(angle)
            elif cls_result == "角度越界":
                range_error_count += 1
            elif cls_result == "格式错误":
                format_error_count += 1
            elif cls_result == "数据缺失":
                missing_count += 1
            print(row["joint"], cls_result, angle)
    
    print("有效数据数量：", valid_count)
    print("角度越界数量：", range_error_count)
    print("格式错误数量：", format_error_count)
    print("数据缺失数量：", missing_count)

    if valid_count > 0:
        mean_angle = sum(valid_angles) / valid_count
        print("有效数据平均值：", mean_angle)
    else:
        print("没有有效数据，无法计算平均值")

if __name__ == "__main__":
    main()
