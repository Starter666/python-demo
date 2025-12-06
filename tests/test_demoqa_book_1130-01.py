import uuid

from api.demoqa_api_1130_01 import DemoQAApi


def test_demoqa_book_flow():
    api = DemoQAApi()

    username = f'user_{uuid.uuid4().hex[:6]}'
    password = 'Test@1234'

    r_register = api.register(username,password)
    res_reg = r_register.json()
    print('注册返回：',res_reg)

    assert r_register.status_code == 201
    user_id=res_reg['userID']


    # 获取用户token
    r_login = api.login(username,password)
    res_login = r_login.json()
    print('登录返回：',res_login)

    assert r_login.status_code==200
    assert res_login['status']=='Success'
    assert 'token' in res_login

    token = res_login['token']

    # 添加书籍给用户
    isbn = "9781449325862"
    r_add = api.add_books(user_id, isbn, token)
    res_add = r_add.json()
    print('添加书籍：', res_add)

    assert r_add.status_code==201
    assert res_add['books'][0]['isbn']== isbn


    # 携带token 查询用户详情
    r_user = api.get_user(user_id,token)
    res_user = r_user.json()
    print('用户信息返回：',res_user)

    assert r_user.status_code == 200
    assert res_user['username']==username
    assert res_user['books'][0]['isbn']==isbn


    # 删除书籍
    r_del = api.delete_book(user_id,isbn,token)
    print('删除书籍:',r_del.status_code)
    assert r_del.status_code==204


    # 清除用户
    r_del_user = api.delete_user(user_id,token)
    print('删除用户:',r_del_user.status_code)
    assert r_del.status_code ==204



