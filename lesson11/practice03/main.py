from object_programming.lesson11.practice03.user import User

# ユーザー名を入力
username = input("ユーザー名を入力してください：")

# パスワードを入力
password = input("パスワードを入力してください：")

# ユーザー名の入力チェックを行う
# 戻り値は True または False
is_username_valid = User.is_valid_username(username)

# ユーザー名が不正な場合
if not is_username_valid:
    print("ユーザー名は3～12文字で入力してください")

# パスワードの入力チェックを行う
# 戻り値は True または False
is_password_valid = User.is_valid_password(password)

# パスワードが不正な場合
if not is_password_valid:
    print("パスワードは8文字以上で、スペースを含まないようにしてください")

# ユーザー名とパスワードの両方が正しい場合
if is_username_valid and is_password_valid:

    # Userオブジェクトを作成
    user = User(username)

    # 登録完了メッセージを表示
    print(f"{user.username}さんを登録しました")