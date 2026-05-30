def load_data(path):
    """读了txt文件,返回每一行投诉的列表"""
    try:
        with open(path,"r",encoding="utf-8")as f:
            lines = [line.strip()for line in f.readlines()if line.strip()]
            return lines
    except Exception as e:
            print(f"读取文件出错:{e}")
            return[]