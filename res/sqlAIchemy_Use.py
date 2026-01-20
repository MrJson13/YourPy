import datetime
from operator import and_, or_
import random
import string
from xmlrpc.client import DateTime
from sqlalchemy import create_engine, Column, String, Integer
from sqlalchemy.orm import declarative_base, sessionmaker

# 创建 ORM 基类,用于定义数据库表的结构
Base = declarative_base()
 
 
# 定义 User 模型，与数据库中的 users 表对应
class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    email = Column(String, unique=True,comment='邮箱')
    createtime = Column(String, comment="创建时间")
 
 
class CreateDataBase:
    def __init__(self):
        # 创建数据库引擎
        self.engine = create_engine('mssql+pyodbc://sa:123456@192.168.101.35/Sam_DB?driver=ODBC+Driver+17+for+SQL+Server')
 
        # 创建所有定义的表
        Base.metadata.create_all(self.engine)
 
        # 创建会话类
        Session = sessionmaker(bind=self.engine)
 
        # 创建会话对象
        self.session = Session()
 
    def add(self, name, email, createtime):
        """添加"""
        # 添加一个新的用户
        new_user = User(name=name, email=email, createtime=createtime)
        self.session.add(new_user)
 
        # 提交更改到数据库
        self.session.commit()
 
    def update(self, name, email, id=1):
        """修改"""
        update_user = self.session.query(User).filter_by(id=id).first()
        update_user.name = name
        update_user.email = email
        self.session.commit()
 
    def delete(self, id=1):
        """删除"""
        user_to_delete = self.session.query(User).filter_by(id=id).first()
        self.session.delete(user_to_delete)
        self.session.commit()
 
    def read(self):
        """查询"""
        # 查询所有用户
        users = self.session.query(User).all()
        users_filter_by = self.session.query(User).filter(User.id==1).first()
        users_filter_by_condition = self.session.query(User).filter(or_(and_(User.id>1,User.id<5),User.name.in_(["Alice", "James"]))).all()
        for user in users:
            print(user.id, user.name, user.email)
        print('-'*50)    
        print(users_filter_by.id, users_filter_by.name, users_filter_by.email)
        print('-'*50)
        for u2 in users_filter_by_condition:
            print(u2.id, u2.name, u2.email, u2.createtime)        
 
    def __del__(self):
        # 关闭会话
        self.session.close()
 
 
if __name__ == '__main__':
    database = CreateDataBase()
    # database.add(name="Jams", email=f"{random.randint(1,11)*1000}@qq.com",createtime=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    # database.update(name="James", email="456@qq.com", id=9)
    # database.delete(id=2)
    database.read()