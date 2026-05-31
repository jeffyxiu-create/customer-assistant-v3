from reply_engine import get_reply
from result_save import save_to_csv
from file_loader import load_complaints


def process_single(complaint):
    """处理单条投诉"""
    category, reply = get_reply(complaint)
    save_to_csv(complaint,category,reply)
    print(f"投诉内容:{complaint}")
    print(f"自动分类:{category}")
    print(f"系统回复:{reply}")
    print("-" * 50)

def process_batch(filepath):
    """批理处理投诉文件"""
    complaints = load_complaints(filepath)
    print(f"共读取到{len(complaints)}条投诉,开始处理...\n")
    for complaint in complaints:
        process_single(complaint)
    print(f"\n处理完成,报表已保存到data/result.csv")

if __name__ == "__main__":
    #单条测试
    #process_single("物流太慢,几十天没到货")

    #批量测试
    process_batch("data/test_complaints.txt")
