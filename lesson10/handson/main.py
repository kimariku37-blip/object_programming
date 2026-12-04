# 支払いの親クラス
class Payment:

    # 支払い処理
    def pay(self, amount):
        print(f"{amount}円を支払いました。")


# 現金支払いクラス
class CashPayment(Payment):

    # 親クラスのpay()をオーバーライド
    def pay(self, amount):
        print(f"現金で{amount}円を支払いました。")


# クレジットカード支払いクラス
class CardPayment(Payment):

    # 親クラスのpay()をオーバーライド
    def pay(self, amount):
        print(f"クレジットカードで{amount}円を支払いました。")


# QRコード決済クラス
class QRPayment(Payment):

    # 親クラスのpay()をオーバーライド
    def pay(self, amount):
        print(f"QRコード決済で{amount}円を支払いました。")


# 会計を行う関数
def checkout(payment, amount):

    # 会計開始
    print("===== 会計開始 =====")

    # 支払い処理を実行
    # payment の種類に応じて呼ばれる pay() が変わる
    payment.pay(amount)

    # 会計終了
    print("===== 会計終了 =====")


# 各支払い方法のインスタンスをリストに格納
payments = [
    CashPayment(),
    CardPayment(),
    QRPayment(),
    CashPayment(),
    CardPayment()
]


# リスト内の全ての支払い方法で会計を実行
for payment in payments:

    # 1000円の支払いを行う
    checkout(payment, 1000)