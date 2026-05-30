from pathlib import Path

def save_result(complaint,reply):
    # 获取当前脚本所在目录
    base_dir = Path(__file__).resolve().parent
    # 动态构建 data/result.txt 的绝对路径
    file_path = base_dir / "data" / "result.txt"
    file_path.parent.mkdir(parents=True, exist_ok=True)

    with open(file_path,"a",encoding="utf-8")as f :
        f.write(f"问题：{complaint}\n")
        f.write(f"回复：{reply}\n")
        f.write("-" *20 + "\n")
        
