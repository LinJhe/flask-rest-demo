from flask_restful import Resource, reqparse

user_list = []



def min_length_str(min_length):
    def validate(s):
        if s is None:
            raise Exception('password required')

        if not isinstance(s, str):
            raise Exception('password format error')
        s = str(s)

        if len(s) >= min_length:
            return s

        raise Exception(
            "String must be at least %i characters long" % min_length
        )

    return validate


# 定義一個 API 資源類別
# HelloWorld 繼承 Resource，代表它是一個 REST API endpoint
class HelloWorld(Resource):

    # 定義 GET 方法
    # 當使用者用瀏覽器或工具發送 GET 請求到指定路徑時，就會執行這個函式
    def get(self):

        # 回傳文字給使用者
        return 'hello world'

#用戶繼承resource
class User(Resource):
    
    parser = reqparse.RequestParser()
    parser.add_argument(
        'password', type=min_length_str(5), required=True, 
        help='{error_msg}'
    )

    def get(self, username):
        """
        get user detail information
        """
        for user in user_list:
            if user['username'] == username:
                return user
        return {'message': 'user not found'}, 404
    
    def post(self, username):
        """ create a user"""

        data = User.parser.parse_args()
        
        print(data)

        user = {
            'username': username,
            'password': data.get('password')
        }
        user_list.append(user)
        return user, 201

    def delete(self, username):
        """ delete user """
        user_find = None
        for user in user_list:
            if user['username'] == username:
                user_find = user
        if user_find:
            user_list.remove(user_find)
            return user_find
        
        else:
            return{'message': 'user not found'}, 204

    def put(self, username):
        """update user"""
        user_find = None
        for user in user_list:
            if user['username'] == username:
                user_find = user
        if user_find:
            data = User.parser.parse_args()
            user_list.remove(user_find)
            user_find['password'] = request.get_json()['password']
            user_list.append(user_find)
            return user_find
        else:
            return{'message': "user not found"}, 204




class UserList(Resource):

    def get(self):
        return user_list