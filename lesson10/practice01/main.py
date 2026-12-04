# 従業員を表す親クラス
class Employee:

    # コンストラクタ
    def __init__(self, name):
        # 従業員名を保存
        self.name = name

    # 業務を行うメソッド
    # 子クラスでオーバーライドして使用する
    def work(self):
        print(f"{self.name}は業務を行います。")


# エンジニアクラス
class Engineer(Employee):

    # 業務内容をオーバーライド
    def work(self):
        print(f"{self.name}はプログラムを開発します。")


# デザイナークラス
class Designer(Employee):

    # 業務内容をオーバーライド
    def work(self):
        print(f"{self.name}はWebサイトをデザインします。")


# 営業クラス
class Salesperson(Employee):

    # 業務内容をオーバーライド
    def work(self):
        print(f"{self.name}は顧客に商品を提案します。")


# 業務開始・終了を行う関数
def start_work(employee):

    # 業務開始メッセージ
    print("===== 業務開始 =====")

    # 従業員の業務を実行
    # オブジェクトに応じて呼ばれる work() が変わる
    employee.work()

    # 業務終了メッセージ
    print("===== 業務終了 =====")


# 各従業員のインスタンスを作成
employees = [
    Engineer("田中"),
    Designer("佐藤"),
    Salesperson("鈴木"),
    Engineer("高橋"),
    Designer("伊藤")
]


# リスト内の全従業員の業務を実行
for employee in employees:

    # 共通の関数で業務開始
    start_work(employee)
    