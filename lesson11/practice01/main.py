from object_programming.lesson11.practice01.student import Student

# Studentオブジェクトを3人分作成
student1 = Student("田中", "S001")
student2 = Student("佐藤", "S002")
student3 = Student("鈴木", "S003")

# クラス変数の学校名を変更
# 全員共通の値なので全オブジェクトに反映される
Student.school_name = "XYZ専門学校"

# 学校名を表示
print(f"学校名：{Student.school_name}")

# 各学生の学籍番号と名前を表示
print(f"{student1.student_id}：{student1.name}")
print(f"{student2.student_id}：{student2.name}")
print(f"{student3.student_id}：{student3.name}")

# 登録された学生数を表示
print(f"登録人数：{Student.student_count}人")

#---------------------------------------------------------------------

#違う問いの答え
from object_programming.lesson11.practice01.student import Student

# Studentオブジェクトを3人分作成
student1 = Student("田中", "S001")
student2 = Student("佐藤", "S002")
student3 = Student("鈴木", "S003")

# クラス変数を変更
Student.school_name = "XYZ専門学校"

# student1の名前だけ変更
# インスタンス変数なのでstudent1だけ変わる
student1.name = "山田"

# 学校名と名前を表示
print(f"{Student.school_name}：{student1.name}")
print(f"{Student.school_name}：{student2.name}")
print(f"{Student.school_name}：{student3.name}")

# 登録人数を表示
print(f"登録人数：{Student.student_count}人")