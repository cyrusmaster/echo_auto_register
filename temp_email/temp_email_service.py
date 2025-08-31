import requests, random, string, re, time

BASE = "https://api.mail.tm"


# 1 获取一个随机临时邮箱
def get_temp_email(retries=3, delay=5):
    for attempt in range(retries):
        try:
            # 随机邮箱前缀
            user = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
            # 获取可用域名
            domain = requests.get(f"{BASE}/domains", timeout=5).json()["hydra:member"][0]["domain"]
            email = f"{user}@{domain}"
            password = ''.join(random.choices(string.ascii_letters + string.digits, k=12))

            # 创建邮箱
            requests.post(f"{BASE}/accounts", json={"address": email, "password": password}, timeout=5)

            # 登录拿 token
            token = requests.post(f"{BASE}/token", json={"address": email, "password": password}, timeout=5).json()["token"]
            return email, token
        except requests.exceptions.RequestException as e:
            print(f"❌ 网络请求失败，第 {attempt + 1} 次重试: {e}")
            time.sleep(delay)
        raise ConnectionError("连续多次请求失败，无法获取临时邮箱")




# 2 从临时邮箱收件箱提取验证码
def get_verification_code(token, timeout=150,interval=3):
    headers = {"Authorization": f"Bearer {token}"}
    end = time.time() + timeout
    ##轮询
    while time.time() < end:
        try:
            # 调
            resp = requests.get(f"{BASE}/messages", headers=headers, timeout=5)
            resp.raise_for_status()
            data = resp.json()
            msgs = data.get("hydra:member", [])
            if msgs:
                msg_id = msgs[0]["id"]
                if not msg_id:
                    print("邮件没有 ID 字段")
                    continue
                mail_resp = requests.get(f"{BASE}/messages/{msg_id}", headers=headers, timeout=5)
                mail_resp.raise_for_status()
                mail = mail_resp.json()

                subject = mail.get("subject", "(无标题)")
                body = mail.get("text", "")

                # print("📩 邮件标题:", subject)
                # print("📩 邮件正文:", body)

                # 提取验证码
                codes = re.findall(r"\d{4,8}", body)
                if codes:
                    return codes[0]  # 返回第一个验证码

        except requests.exceptions.Timeout:
            print("⏳ 请求超时，重试中...")
        except requests.exceptions.RequestException as e:
            print(f"❌ 网络请求错误: {e}")
        except (KeyError, ValueError) as e:
            print(f"❌ 数据解析错误: {e}")
        except Exception as e:
            print(f"⚠️ 未知错误: {e}")

        time.sleep(interval)
    return None