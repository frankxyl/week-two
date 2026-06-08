import re
s = input("输入文本：")
# 中文标点转英文
s = s.replace("，",",").replace("。",".").replace("！","!").replace("？","?")
# 多余空格变1个
s = re.sub(r"\s+"," ",s.strip())
print(s)