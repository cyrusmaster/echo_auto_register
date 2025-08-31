import requests


#  调用注册api
def register_account(  username, password, email, codeMSg, codeEmail,driver=None):
    # 保持同一 session，拿 cookies
    # cookies = {c['name']: c['value'] for c in driver.get_cookies()}
    # print(" cookies:", cookies)
    headers = {
        "Content-Type": "application/json;charset=utf-8",
        "User-Agent": "Mozilla/5.0 ..."
    }
    data = {
        "userName": username,
        "passWord": password,
        "email": email,
        "codeMSg": codeMSg,
        "codeEmail": codeEmail
    }

    cookies = None
    if driver is not None:
        cookies = {c['name']: c['value'] for c in driver.get_cookies()}

    resp = requests.post("http://43.139.23.120:9090/seerAccount/register/addRegisterUser",
                         json=data, headers=headers, cookies=cookies)
    return resp.json()

