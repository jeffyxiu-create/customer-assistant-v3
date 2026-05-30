def get_ai_reply(complaint):
    """这是你的AI大脑，负责接收问题并返回回复"""
    prompt = f"""
【客户原始反馈】：{complaint}
你是一名专业诚恳的企业专属客服，请针对以上这条客户问题，严格按下面4点完整真诚回复：
1. 问题分析：精准定位本次客户遇到的具体痛点
2. 官方回复：给到客户清晰的解释与说明
3. 安抚致歉：真诚表达歉意与共情
4. 后续方案：给出明确可落地的解决与跟进办法

全程礼貌客气、语气柔和诚恳。
"""
    return prompt
if __name__ =="__main__":
        a = "东西坏了"
        result_prompt = get_ai_reply(a)
        print(result_prompt)