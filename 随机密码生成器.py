import random
import string

def generate_password():

    chars = string.ascii_letters + string.digits

   
    password = ''.join(random.choice(chars) for _ in range(8))

    print(f"生成的8位随机密码：{password}")


generate_password()