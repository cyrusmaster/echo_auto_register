import ctypes
import os
import time

from echo.register_accout import register_account
from echo.send_email import send_verification_request
from echo.user_pass.random_str7 import random_str
from temp_email.temp_email_service import get_temp_email, get_verification_code


if __name__ == "__main__":

    # 1. 获取临时邮箱
    email, token = get_temp_email()
    print("✅ 获取随机邮箱:", email)

    # 2. 调接口发送验证码
    resp = send_verification_request(email)
    # echo 60020 为成功相应码
    if resp.get("code") == 60020:
        print("✅ 验证码发送成功!")
        time.sleep(1)
    else:
        print(f"❌ 验证码发送失败: {resp}")

    # 3. 从临时邮箱收件箱里拿验证码
    print("    [获取验证码中...]")
    codeEmail = get_verification_code(token)
    print("✅ 邮箱验证码为:", codeEmail)


    # 4. 获取前端验证码
    # codeMSg, driver = get_frontend_captcha()
    # print("✅ orc验证码为:", codeMSg)

    # 5 生成user pass 并记录
    username = password = random_str()
    # 保存到文件（追加写入）
    file_path = "accounts.txt"
    with open(file_path, "a", encoding="utf-8") as f:
        f.write(f"username={username}, password={password}\n")

    print(f"✅ 账户已生成 ")
    print(f"    [信息已保存到] {os.path.abspath(file_path)}")

    # 6. 调用注册接口
    result = register_account( username, password, email, '12345', codeEmail)
    if result.get("code") == 60030:
        print("✅ 注册成功！ 账户密码：",username)
    else:
        print(f"❌ 注册失败: {result}")



    # 6. 创建进程 执行cmd

    cmd_path = r".\cmd\MachineGuid.cmd"

    # 直接在控制台输出
    # subprocess.run(f'start "" "{cmd_path}"', shell=True)

    ctypes.windll.shell32.ShellExecuteW(
        None,  # hwnd
        "runas",  # verb，runas 表示以管理员权限运行
        cmd_path,  # 文件路径
        None,  # 参数
        None,  # 工作目录
        1  # 显示窗口，1=SW_SHOWNORMAL
    )
