import pytest
import uuid
from api.demoqa_api import DemoQAApi

@pytest.fixture(scope="module")
def demoqa_user_with_books():
    """
    用户 + 多书籍 fixture
    """
    api = DemoQAApi()
    username = f"user_{uuid.uuid4().hex[:6]}"
    password = "Test@1234"

    # ---------- 注册 ----------
    r_register = api.register(username, password)
    res_reg = r_register.json()
    assert r_register.status_code == 201
    user_id = res_reg["userID"]

    # ---------- 登录 ----------
    r_login = api.login(username, password)
    res_login = r_login.json()
    assert r_login.status_code == 200
    token = res_login["token"]

    # ---------- 添加多本书 ----------
    book_isbns = ["9781449325862", "9781449331818", "9781491904244"]
    added_books = []
    for isbn in book_isbns:
        r_add = api.add_books(user_id, isbn, token)
        res_add = r_add.json()
        assert r_add.status_code == 201
        added_books.append(res_add["books"][0]["isbn"])

    # yield 给测试用例使用
    yield {
        "api": api,
        "username": username,
        "user_id": user_id,
        "token": token,
        "books": added_books
    }

    # ---------- 测试结束后清理 ----------
    for isbn in added_books:
        api.delete_book(user_id, isbn, token)
    api.delete_user(user_id, token)


import pytest

@pytest.mark.parametrize("isbn", ["9781449325862", "9781449331818", "9781491904244"])
def test_user_book_info(demoqa_user_with_books, isbn):
    api = demoqa_user_with_books["api"]
    user_id = demoqa_user_with_books["user_id"]
    token = demoqa_user_with_books["token"]

    r_user = api.get_user(user_id, token)
    res_user = r_user.json()
    print(f"用户书籍信息：{res_user}")

    assert r_user.status_code == 200
    # 验证当前 isbn 已在用户书籍列表
    user_isbns = [b["isbn"] for b in res_user.get("books", [])]
    assert isbn in user_isbns
