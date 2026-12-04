# Deliveryクラスをインポート
from object_programming.lesson11.practice04.delivery import Delivery


# 店舗受け取りクラス
# Deliveryクラスを継承する
class StorePickup(Delivery):

    # コンストラクタ
    def __init__(self, weight):

        # 親クラスのコンストラクタを呼び出す
        # 配送方法名は「店舗受け取り」
        # 重量は引数で受け取る
        super().__init__("店舗受け取り", weight)

    # 配送料金を計算するメソッド
    # 親クラスの抽象メソッドをオーバーライド
    def calculate_fee(self):

        # 店舗受け取りは送料がかからない
        return 0