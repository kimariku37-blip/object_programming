# Deliveryクラスをインポート
from object_programming.lesson11.practice04.delivery import Delivery


# お急ぎ配送クラス
# Deliveryクラスを継承している
class ExpressDelivery(Delivery):

    # コンストラクタ
    def __init__(self, weight):

        # 親クラスのコンストラクタを呼び出す
        # 配送方法名は固定で「お急ぎ配送」
        # 重量は引数で受け取る
        super().__init__("お急ぎ配送", weight)

    # 抽象メソッドをオーバーライド
    # お急ぎ配送の料金を計算する
    def calculate_fee(self):

        # 基本料金800円
        # ＋ 1kgごとに150円加算
        return 800 + self.weight * 150