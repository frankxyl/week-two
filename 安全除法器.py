def safe_divide():
    try:
        
        a = float(input("请输入被除数："))
        b = float(input("请输入除数："))

        
        result = a / b
        print(f"✅ 结果：{a} / {b} = {result}")

    except ZeroDivisionError:
        print(" 错误：除数不能为0！")
    except ValueError:
        print("错误：请输入有效的数字！")

# 运行
safe_divide()