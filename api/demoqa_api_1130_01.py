import  requests

BASE = 'https://demoqa.com'

class DemoQAApi:
    '''
    session()是一个后台一直打开的浏览器，你所有的 API 请求都在这个浏览器里执行，因此：
•	登录状态不会丢
•	cookie 会自动保存
•	请求更快
•	公共 header 可以一次配置
•	代码更简洁、更专业
    '''
    def __init__(self):
        self.session = requests.session()

    # 注册
    def register(self,username,password):
        url = f'{BASE}/Account/v1/User'
        return self.session.post(url,json={
            'userName':username,
            'password':password
        })

    # 登录
    def login(self,username,password):
        url=f'{BASE}/Account/v1/GenerateToken'
        return self.session.post(url,json={
            'userName': username,
            'password': password
        })

    # 查询用户书本信息（需要token)
    def get_user(self,user_id,token):
        url = f'{BASE}/Account/v1/User/{user_id}'
        headers = {'Authorization':f'Bearer {token}'}
        return self.session.get(url,headers=headers)

    # 添加书籍给用户
    def add_books(self,user_id,isbn,token):
        url = f'{BASE}/BookStore/v1/Books'
        headers = {'Authorization':f"Bearer {token}"}
        payload = {
            'userId':user_id,
            'collectionOfIsbns':[{'isbn':isbn}]
        }
        return self.session.post(url,headers=headers,json=payload)

    # 删除用户的某本书籍
    def delete_book(self,user_id,isbn,token):
        url = f"{BASE}/BookStore/v1/Book"
        headers ={'Authorization':f'Bearer {token}'}
        payload = {
            'isbn':isbn,
            'userId':user_id
        }
        return self.session.delete(url,headers=headers,json=payload)

    # 删除用户
    def delete_user(self,user_id,token):
        url = f'{BASE}/Account/v1/User/{user_id}'
        headers = {'Authorization':f'Bearer {token}'}
        return self.session.delete(url,headers=headers)
