
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from selenium import webdriver



#  1 一开始思路
# 前端验证码是 一次性生成并绑定到当前页面 session 的，所以你必须保证：
# 获取验证码与提交注册接口在同一 session 下
# 验证码没有被刷新或过期

# 2 发现
# 前端验证码主要是 防止人工填写或自动化提交表单
# API 调用绕过了前端页面，前端验证码根本不会被服务器验证
# 服务器在你调用注册接口的时候 根本不检查这个字段
# 也就是说，你传给 API 的 codeMSg 可以随便写，API 只会检查邮箱验证码 codeEmail


# 废弃  因为后端不验证图片验证码

def get_frontend_captcha():
    driver = webdriver.Chrome()
    driver.get("http://www.echo61.online/register")


    # 等待验证码 div 出现
    WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "div.ValidCode"))
    )
    captcha_div = driver.find_element("css selector", "div.ValidCode")
    # codeMSg = "".join([span.text for span in captcha_div.find_elements("tag name", "span")])
    codeMSg = "".join([span.text for span in captcha_div.find_elements(By.TAG_NAME, "span")])

    # import time
    # time.sleep(2)
    # WebDriverWait(driver, 5).until(lambda d: len(d.get_cookies()) > 0)


    cookies = {c['name']: c['value'] for c in driver.get_cookies()}

    print(" cookies:", cookies)
    # return codeMSg, driver, cookies  # 返回 driver 保持 session
    return codeMSg, driver  # 返回 driver 保持 session
