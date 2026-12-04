# 現金支払いクラス
class CashPayment:

    # 所持金を初期化
    def __init__(self, balance):
        self.balance = balance

    # 現金で支払うメソッド
    def pay_cash(self, amount):

        # 所持金が支払い金額以上あるか確認
        if self.balance >= amount:

            # 支払い分を残高から引く
            self.balance -= amount

            print(f"現金で{amount}円を支払いました。")

            # 支払い成功
            return True

        # 残高不足
        print("現金が不足しています。")

        # 支払い失敗
        return False


# カード支払いクラス
class CardPayment:

    # 利用可能額を初期化
    def __init__(self, available_amount):
        self.available_amount = available_amount

    # カードで支払うメソッド
    def pay_card(self, amount):

        # 利用可能額が足りるか確認
        if self.available_amount >= amount:

            # 利用可能額を減らす
            self.available_amount -= amount

            print(f"カードで{amount}円を支払いました。")

            # 支払い成功
            return True

        # 利用可能額不足
        print("カードの利用可能額が不足しています。")

        # 支払い失敗
        return False


# 会計処理
def checkout(payment_type, payment, amount):

    print("===== 会計開始 =====")

    # 支払い方法が現金の場合
    if payment_type == "cash":
        result = payment.pay_cash(amount)

    # 支払い方法がカードの場合
    elif payment_type == "card":
        result = payment.pay_card(amount)

    # その他の支払い方法
    else:
        print("対応していない支払い方法です。")
        return

    # 支払い結果を判定
    if result:
        print("会計が完了しました。")
    else:
        print("会計に失敗しました。")

    print("===== 会計終了 =====")


# 現金残高1500円
cash = CashPayment(1500)

# カード利用可能額800円
card = CardPayment(800)

# 現金で1000円支払う
checkout("cash", cash, 1000)

# カードで1000円支払う
checkout("card", card, 1000)