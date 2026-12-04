# ユーザーを表すクラス
class User:

    # コンストラクタ
    # ユーザー名を保存する
    def __init__(self, username):
        self.username = username

    # ユーザー名が正しいかチェックする静的メソッド
    @staticmethod
    def is_valid_username(username):

        # 3文字以上12文字以下ならTrueを返す
        # それ以外はFalseを返す
        return 3 <= len(username) <= 12

    # パスワードが正しいかチェックする静的メソッド
    @staticmethod
    def is_valid_password(password):

        # 8文字以上
        # かつ
        # スペースを含まない場合にTrueを返す
        return len(password) >= 8 and " " not in password