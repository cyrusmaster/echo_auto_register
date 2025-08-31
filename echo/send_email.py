import requests



# 1 调用目标网站接口，发送验证码
def send_verification_request(email):
    url = "http://43.139.23.120:9090/seerAccount/register/sendEmail"
    headers = {
        "accept": "application/json, text/plain, */*",
        "content-type": "application/json;charset=utf-8",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
        "origin": "http://www.echo61.online",
        "referer": "http://www.echo61.online/register",
    }
    body = {
        "userName": "",
        "email": email,
        "codeMSg": "",
        "codeEmail": ""  # 留空，服务器会发邮件
    }
    r = requests.post(url, json=body, headers=headers)
    return r.json()

