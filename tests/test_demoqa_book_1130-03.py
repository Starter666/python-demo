import uuid

import pytest

from api.demoqa_api_1130_01 import DemoQAApi
'''
test_1130_01.py basic flow
test_demoqa_book_flow_1130-01.py —封装接口到demoqa_api_1130_01.api
test_demoqa_book_flow_1130-02.py -pytest fixture 封装 token
test_demoqa_book_flow_1130-03.py -fixture封装多本书籍
'''

@pytest.fixture(scope='module')
def demoqa_user_with_books():
    '''
    完整用户 + 书籍 fixture
    '''
    api = DemoQAApi()
    username = f'user_{uuid.uuid4().hex[:6]}'
    password = 'Test@1234'

    # register
    r_register = api.register(username,password)
    res_reg = r_register.json()
    assert r_register.status_code == 201
    user_id = res_reg['userID']

    # login
    r_login = api.login(username,password)
    res_login = r_login.json()
    assert r_login.status_code == 200
    token = res_login['token']

    # add multiple books
    book_isbns = ["9781449325862", "9781449331818", "9781491904244"]
    added_books = []
    for isbn in book_isbns:
        r_add = api.add_books(user_id,isbn,token)
        res_add=r_add.json()
        assert r_add.status_code ==201
        added_books.append(res_add['books'][0]['isbn'])

    #返回字典，方便后续用例使用
    yield {'api':api,'username':username,'user_id':user_id,'token':token,'books':added_books}

    #测试结束后清理用户数据
    for isbn in added_books:
        api.delete_book(user_id,isbn,token)
    api.delete_user(user_id,token)

@pytest.mark.parametrize("isbn", ["9781449325862", "9781449331818", "9781491904244"])
def test_user_book_info(demoqa_user_with_books,isbn):
    api = demoqa_user_with_books['api']
    user_id = demoqa_user_with_books['user_id']
    token = demoqa_user_with_books['token']

    r_user=api.get_user(user_id,token)
    res_user=r_user.json()
    print('用户信息：',res_user)

    assert r_user.status_code==200
    user_isbns = [b['isbn'] for b in res_user.get('books',[])]
    assert isbn in user_isbns


