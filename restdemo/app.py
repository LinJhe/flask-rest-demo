# 從 Flask 套件匯入 Flask 類別
# Flask 是用來建立 Web 應用程式的核心工具
from flask import Flask

# 從 flask_restful 匯入 Resource 和 Api
# Resource：用來定義 REST API 的資源類別
# Api：用來把 Resource 綁定到 Flask app 上
from flask_restful import Api
from flask_sqlalchemy import SQLAlchemy

from resource.user import User, UserList
from resource.hello import HelloWorld


# 建立一個 Flask 應用程式實例
# __name__ 代表目前這個 Python 檔案的名稱
app = Flask(__name__)

# 建立 Flask-RESTful 的 API 物件
# 讓這個 Flask app 可以使用 RESTful API 的寫法
api = Api(app)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///demo.db"
db = SQLAlchemy()
db.init_app(app)







# 把 HelloWorld 這個資源綁定到網址路徑 '/'
# 也就是當使用者訪問 http://127.0.0.1:5000/ 時
# 會執行 HelloWorld 裡面的 get() 方法
api.add_resource(HelloWorld, '/')
api.add_resource(User, '/user/<string:username>')
api.add_resource(UserList, '/users')

# 判斷這個檔案是否是被直接執行
# 如果你執行 python app.py，這個條件就會成立
if __name__ == "__main__":

    # 啟動 Flask 開發伺服器
    # debug=True 代表開啟除錯模式，修改程式後通常會自動重啟
    app.run(debug=True)