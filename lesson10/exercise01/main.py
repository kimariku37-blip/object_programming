# 配送方法の親クラス
class Delivery:
    def __init__(self, name):
        # 配送方法名を保存
        self.name = name

    # 配送料を計算するメソッド
    # 子クラスでオーバーライドして使用する
    def calculate_fee(self, weight):
        pass


# 通常配送クラス
class StandardDelivery(Delivery):
    def __init__(self):
        # 親クラスのコンストラクタを呼び出し
        super().__init__("通常配送")

    # 500円 + 重量×100円
    def calculate_fee(self, weight):
        return 500 + weight * 100


# 速達配送クラス
class ExpressDelivery(Delivery):
    def __init__(self):
        # 配送方法名を設定
        super().__init__("速達配送")

    # 800円 + 重量×150円
    def calculate_fee(self, weight):
        return 800 + weight * 150


# クール便クラス
class CoolDelivery(Delivery):
    def __init__(self):
        # 配送方法名を設定
        super().__init__("クール便")

    # 1000円 + 重量×200円
    def calculate_fee(self, weight):
        return 1000 + weight * 200


# 一律配送クラス
class FlatRateDelivery(Delivery):
    def __init__(self):
        # 配送方法名を設定
        super().__init__("一律配送")

    # 重量に関係なく1200円
    def calculate_fee(self, weight):
        return 1200


# 配送料を表示する関数
def show_shipping_fee(shipping, weight):
    # 配送料を計算
    fee = shipping.calculate_fee(weight)

    # 配送情報を表示
    print(f"配送方法：{shipping.name}")
    print(f"重量：{weight}kg")
    print(f"配送料：{fee}円")
    print()


# 配送方法のインスタンスをリストに格納
shippings = [
    StandardDelivery(),
    ExpressDelivery(),
    CoolDelivery(),
    FlatRateDelivery()
]

print("===== 配送料の確認 =====")
print()

# リスト内のすべての配送方法で配送料を表示
for shipping in shippings:
    # 同じコードで各配送方法を処理
    # （ポリモーフィズム）
    show_shipping_fee(shipping, 3)