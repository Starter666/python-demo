import pytest
import uuid
from api.demoqa_api import DemoQAApi

@pytest.fixture(scope="module")
def demoqa_token():
    """
    注册用户 + 登录获取 token 的 fixture
    scope="module" 表示一个测试模块只执行一次
    """
    api = DemoQAApi()
    username = f"user_{uuid.uuid4().hex[:6]}"
    password = "Test@1234"

    # 注册
    r_register = api.register(username, password)
    res_reg = r_register.json()
    assert r_register.status_code == 201
    user_id = res_reg["userID"]

    # 登录
    r_login = api.login(username, password)
    res_login = r_login.json()
    assert r_login.status_code == 200
    token = res_login["token"]

    # 返回字典，方便后续用例使用
    yield {"api": api, "username": username, "user_id": user_id, "token": token}

    # 测试结束后清理用户数据
    api.delete_user(user_id, token)


def test_add_book(demoqa_token):
    api = demoqa_token["api"]
    user_id = demoqa_token["user_id"]
    token = demoqa_token["token"]

    isbn = "9781449325862"
    r_add = api.add_books(user_id, isbn, token)
    res_add = r_add.json()
    print("添加书籍：", res_add)

    assert r_add.status_code == 201
    assert res_add["books"][0]["isbn"] == isbn


def test_get_user_books(demoqa_token):
    api = demoqa_token["api"]
    user_id = demoqa_token["user_id"]
    token = demoqa_token["token"]

    r_user = api.get_user(user_id, token)
    res_user = r_user.json()
    print("用户信息：", res_user)

    assert r_user.status_code == 200
    assert len(res_user.get("books", [])) > 0

def test_user_book_info(demoqa_user_with_book):
    api = demoqa_user_with_book["api"]
    user_id = demoqa_user_with_book["user_id"]
    token = demoqa_user_with_book["token"]
    isbn = demoqa_user_with_book["isbn"]

    # 查询用户信息
    r_user = api.get_user(user_id, token)
    res_user = r_user.json()
    print("用户信息：", res_user)

    # 断言用户书籍已添加
    assert r_user.status_code == 200
    assert res_user["books"][0]["isbn"] == isbn
