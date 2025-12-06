import pytest
import requests
# first version--basic scripts
def test_register():
    url =  'https://demoqa.com/Account/v1/User'
    data = {
        "userName": "4019",
        "password": "Test@1234"
    }

    r= requests.post(url, json=data)
    res=r.json()
    print(res)
    # uuid = res['userID']
    # print(uuid)
    assert res['username']=='4019'
    assert 'userID' in res
    assert res['books']==[]


def test_login():
    url = 'https://demoqa.com/Account/v1/GenerateToken'
    data ={"userName":"4019","password":"Test@1234"}
    r = requests.post(url,json=data)
    res =r.json()
    print(res)
    # token = res['token']
    # print(token)
    assert res['result']=='User authorized successfully.'
    assert 'token' in res

@pytest.fixture
def user_info():
    url = 'https://demoqa.com/Account/v1/Login'
    data = {"userName":"name","password":"Test123@"}
    r = requests.post(url, json=data)
    res =r.json()
    print(res)
    uuid = res.get('userId')
    token = res.get('token')
    print('test login uuid / token:',uuid)
    print(token)

    return {
        'userID':uuid,
        'token':token
    }

def test_get_user(user_info):
    # url = 'https://demoqa.com/Account/v1/User/624fafa5-e627-4e4b-8d6a-c96a31d7000d'
    base_url = 'https://demoqa.com/Account/v1/User'
    uuid = user_info['userID']
    token = user_info['token']
    url = f'{base_url}/{uuid}'
    print(url)
    headers = {"Authorization": f"Bearer {token}"}
    data = {"userName":"name","password":"Test123@"}

    r=requests.get(url,headers=headers,json=data)
    res = r.json()
    print(res)
    assert 'books'in res



def test_addbook(user_info):
    isbn = "9781449325862"
    url = 'https://demoqa.com/BookStore/v1/Books'
    uuid = user_info['userID']
    token = user_info['token']
    headers = {"Authorization": f"Bearer {token}"}
    data = {
        "userId": uuid,
        "collectionOfIsbns": [
            {"isbn": isbn}
        ]
    }
    r=requests.post(url,headers=headers,json=data)
    res=r.json()
    print(res)

    assert r.status_code == 201
    assert res["books"][0]["isbn"] == isbn


def test_deletebook(user_info):
    isbn = "9781449325862"
    url = 'https://demoqa.com/BookStore/v1/Book'
    uuid = user_info['userID']
    token = user_info['token']
    headers = {"Authorization": f"Bearer {token}"}
    data = {
        "userId": uuid,
        "isbn": isbn
    }
    r=requests.delete(url,headers=headers,json=data)
    assert r.status_code == 204
