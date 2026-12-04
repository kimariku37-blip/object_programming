# Studentクラスを定義
class Student:

    # クラス変数
    # 全員共通の学校名
    school_name = "ABC専門学校"

    # 学生の人数を数えるためのクラス変数
    student_count = 0

    # コンストラクタ
    # オブジェクト作成時に自動で呼ばれる
    def __init__(self, name, student_id):

        # インスタンス変数
        # 学生ごとに異なる値を持つ
        self.name = name
        self.student_id = student_id

        # Studentオブジェクトが作られるたびに
        # 学生数を1増やす
        Student.student_count += 1