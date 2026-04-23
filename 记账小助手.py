import gradio as gr
import csv
import os
from datetime import datetime


# 核心功能：解析你输入的一行话
def parse_and_save(message):
    parts = message.split()

    if len(parts) < 2:
        return "💡 请输入‘金额+空格+事项’，例如：'50 咖啡' 或 '打车 30'"

    amount = None
    category_parts = []

    # 遍历输入的每一部分，寻找哪个是数字，哪个是文字
    for p in parts:
        try:
            # 尝试转换成数字
            temp_amount = float(p)
            # 如果之前还没找到金额，就把这个当作金额
            if amount is None:
                amount = temp_amount
        except ValueError:
            # 如果转不成数字，就当作是记账事项的一部分
            category_parts.append(p)

    category = " ".join(category_parts)

    # 只有当金额和事项都存在时，才写入文件
    if amount is not None and category:
        file_path = "my_ledger.csv"
        file_exists = os.path.isfile(file_path)

        with open(file_path, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            # 如果是新文件，先写表头（方便之后导入 Stata 分析）
            if not file_exists:
                writer.writerow(["Time", "Amount", "Category"])

            # 写入当前时间、金额和事项
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M")
            writer.writerow([current_time, amount, category])

        return f"✅ 记录成功！\n💰 金额：{amount} 元\n📝 事项：{category}\n📅 时间：{current_time}"
    else:
        return "🤔 格式好像不对。我需要一个数字和一个名称，中间用空格隔开。示例：'15 早餐'"


# 封装成 Chat 界面
def chat_bot(message, history):
    return parse_and_save(message)


demo = gr.ChatInterface(
    fn=chat_bot,
    title="极简记账小助手 v2.0",
    description="支持一句话记账：输入‘金额 事项’即可自动保存到 CSV 表格中。",
    examples=["50 咖啡", "打车 25.5", "午饭 30"]  # 界面下方显示的示例
)

if __name__ == "__main__":
    # 开启 share=True 方便手机直接访问
    demo.launch(share=True)