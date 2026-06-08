import json
import os


DATA_FILE = "accounts.json"


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []


def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# 添加记录
def add_record(records):
    desc = input("输入备注（如：吃饭、工资）：")
    try:
        money = float(input("输入金额（收入为正，支出为负）："))
        records.append({"desc": desc, "money": money})
        save_data(records)
        print("✅ 添加成功！")
    except:
        print("❌ 输入错误！")
def view_records(records):
    print("\n📜 所有记录：")
    for i, r in enumerate(records, 1):
        print(f"{i}. {r['desc']}：{r['money']}元")


def statistic(records):
    total = sum(r['money'] for r in records)
    income = sum(r['money'] for r in records if r['money'] > 0)
    expense = sum(r['money'] for r in records if r['money'] < 0)
    print(f"\n📊 总收入：{income}")
    print(f"📊 总支出：{expense}")
    print(f"📊 结余：{total}")

def main():
    records = load_data()
    while True:
        print("\n===== 记账本 =====")
        print("1. 添加记录")
        print("2. 查看记录")
        print("3. 统计收支")
        print("4. 保存并退出")
        choice = input("请选择功能：")

        if choice == "1":
            add_record(records)
        elif choice == "2":
            view_records(records)
        elif choice == "3":
            statistic(records)
        elif choice == "4":
            save_data(records)
            print("👋 已保存，退出成功")
            break
        else:
            print("❌ 无效选择")

if __name__ == "__main__":
    main()