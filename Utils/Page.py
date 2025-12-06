import logging
import os, requests
class Helper():
    def get(self,url,headers=''):
        if url:
            r=requests.get(url=url,headers=headers)
            return r
        else:
            try:
                print('接口地址有误！')
            except Exception as M:
                print('错误原因：%s'%M)

    def post(self,url,data,headers=''):
        if url:
            r = requests.post(url=url,json=data,headers=headers)
            return r
        else:
            try:
                print('接口地址有误!')
            except Exception as M:
                print('错误原因：%s'%M)

    def delete(self,url,headers=''):
        if url:
            r = requests.delete(url=url,headers=headers)
            return r
        else:
            try:
                print('接口地址有误！')
            except Exception as M:
                print('错误原因:%s'%M)

    def dirname(self,fileName='',filepath='Data'):
        '''
        :param fileName: 文件名
        :param filepath: 写入指定目录
        :return:
        '''
        return os.path.join(os.path.dirname(os.path.dirname(__file__)),filepath,fileName)

    def Createlog(self,log_content):
        logFile = logging.FileHandler(self.dirname('log.txt','log'),'a',encoding='utf-8')
        fmt=logging.Formatter(fmt='%(asctime)s'-%(name)s-%(levelname)s-%(module)s:%(message)s'')