# Deliveryクラスをインポート
from object_programming.lesson11.practice04.delivery import Delivery


# 通常配送クラス
# Deliveryクラスを継承する
class NormalDelivery(Delivery):

    # コンストラクタ
    def __init__(self, weight):

        # 親クラスのコンストラクタを呼び出す
        # 配送方法名は「通常配送」
        # 重量は引数で受け取る
        super().__init__("通常配送", weight)

    # 配送料金を計算するメソッド
    # 親クラスの抽象メソッドをオーバーライド
    def calculate_fee(self):

        # 基本料金500円
        # ＋ 1kgごとに100円加算
        return 500 + self.weight * 100