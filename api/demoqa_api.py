import requests

BASE = "https://demoqa.com"


class DemoQAApi:
    def __init__(self):
        self.session = requests.Session()

    # 注册
    def register(self, username, password):
        url = f"{BASE}/Account/v1/User"
        return self.session.post(url, json={
            "userName": username,
            "password": password
        })

    # 登录获取 token
    def login(self, username, password):
        url = f"{BASE}/Account/v1/GenerateToken"
        return self.session.post(url, json={
            "userName": username,
            "password": password
        })

    # 查询用户信息（需要 token）
    def get_user(self, user_id, token):
        url = f"{BASE}/Account/v1/User/{user_id}"
        headers = {"Authorization": f"Bearer {token}"}
        return self.session.get(url, headers=headers)

    # 添加书籍
    def add_books(self, user_id, isbn, token):
        url = f"{BASE}/BookStore/v1/Books"
        headers = {"Authorization": f"Bearer {token}"}
        payload = {
            "userId": user_id,
            "collectionOfIsbns": [{"isbn": isbn}]
        }
        return self.session.post(url, headers=headers, json=payload)

    # 删除用户的某本书
    def delete_book(self, user_id, isbn, token):
        url = f"{BASE}/BookStore/v1/Book"
        headers = {"Authorization": f"Bearer {token}"}
        payload = {
            "isbn": isbn,
            "userId": user_id
        }
        return self.session.delete(url, headers=headers, json=payload)

    # 删除用户
    def delete_user(self, user_id, token):
        url = f"{BASE}/Account/v1/User/{user_id}"
        headers = {"Authorization": f"Bearer {token}"}
        return self.session.delete(url, headers=headers)
