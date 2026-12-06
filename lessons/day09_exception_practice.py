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