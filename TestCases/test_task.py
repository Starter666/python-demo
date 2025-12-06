import unittest
from Utils.Page import *
class Totasks(unittest.TestCase,Helper):
    @classmethod
    def setUpClass(cls):
        pass
    @classmethod
    def tearDownClass(cls):
        pass
    def test_register(self):
        url = 'https://demoqa.com/Account/v1/User'
        data ={
            'userName':'22112',
            'password':'Test123@'
        }
        r=self.post(url,data)
        self.assertEquals(r.json()["username"],'22112')
        self.assertEquals(r.status_code,201)
    def test_login(self):
        url ='https://demoqa.com/Account/v1/GenerateToken'
        data ={
             'userName':'01',
            'password':'Test123@'
        }
        r=self.post(url,data)
        self.assertEquals(r.status_code,200)
        self.assertEquals(r.json()['result'],"User authorized successfully.")
    def writeToken(self):
        url ='https://demoqa.com/Account/v1/GenerateToken'
        data ={"userName":"name","password":"Test123@"}
        r = requests.post(url,data)
        with open(self.dirname('Token.md'),'w') as f:
            f.write(r.json()['token'])

    def readToken(self):
        with open(self.dirname('Token.md'),'r') as f:
            return f.read()

    def test_addbook(self):
        url = 'https://demoqa.com/BookStore/v1/Books'
        data = {
  "userId": "624fafa5-e627-4e4b-8d6a-c96a31d7000d",
  "collectionOfIsbns": [
    {
      "isbn": "9781449325862"
    }
  ]
}
if __name__=='__main__':
    unittest.mainverbosity=2