def safe_convert_angle(value):
    try:
        angle = float(value)
        return angle
    except (ValueError, TypeError):
        return None

def safe_read_text(filepath):
    try :
        with open(filepath, "r", encoding = "utf-8") as file:
            content = file.read()
            return content
    except FileNotFoundError:
        return None

def convert_angle_with_log(value):
    try:
        angle = float(value)
    except (ValueError, TypeError):
        print("转换失败")
        return None
    else:
        print("转换成功")
        return angle
    finally:
        print("转换流程结束")

def convert_angle_detailed(value):
    try:
        angle = float(value)
    except ValueError:
        print("数值格式错误")
        return None
    except TypeError:
        print("数据类型错误")
        return None
    else:
        return angle

def classify_angle(value):
    if value is None or (isinstance(value, str) and value.strip() == ""):
        return "数据缺失", None
    else:
        try:
            angle = float(value)
        except (ValueError, TypeError):
            return "格式错误", None
        else:
            if 0 <= angle <= 180:
                return "有效数据", angle
            else:
                return "角度越界", None
