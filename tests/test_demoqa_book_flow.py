import uuid
from api.demoqa_api import DemoQAApi


def test_demoqa_book_flow():
    api = DemoQAApi()

    # ======== 步骤 1：注册 ========
    username = f"user_{uuid.uuid4().hex[:6]}"
    password = "Test@1234"

    r_register = api.register(username, password)
    res_reg = r_register.json()
    print("注册：", res_reg)

    assert r_register.status_code == 201
    user_id = res_reg["userID"]

    # ======== 步骤 2：登录获取 token ========
    r_login = api.login(username, password)
    res_login = r_login.json()
    print("登录：", res_login)

    assert r_login.status_code == 200
    token = res_login["token"]

    # ======== 步骤 3：添加书籍 ========
    isbn = "9781449325862"
    r_add = api.add_books(user_id, isbn, token)
    res_add = r_add.json()
    print("添加书籍：", res_add)

    assert r_add.status_code == 201
    assert res_add["books"][0]["isbn"] == isbn

    # ======== 步骤 4：查询用户信息 ========
    r_user = api.get_user(user_id, token)
    res_user = r_user.json()
    print("用户信息：", res_user)

    assert r_user.status_code == 200
    assert res_user["books"][0]["isbn"] == isbn

    # ======== 步骤 5：删除书籍 ========
    r_del = api.delete_book(user_id, isbn, token)
    print("删除书籍：", r_del.status_code)
    assert r_del.status_code == 204

    # ======== 步骤 6：删除用户（清理数据） ========
    r_delete_user = api.delete_user(user_id, token)
    print("删除用户：", r_delete_user.status_code)
    assert r_delete_user.status_code == 204
