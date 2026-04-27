from flask_restful import Resource
# 定義一個 API 資源類別
# HelloWorld 繼承 Resource，代表它是一個 REST API endpoint
class HelloWorld(Resource):

    # 定義 GET 方法
    # 當使用者用瀏覽器或工具發送 GET 請求到指定路徑時，就會執行這個函式
    def get(self):

        # 回傳文字給使用者
        return 'hello world'