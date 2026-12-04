# 商品を表すクラス
class Product:

    # クラス変数
    # 全商品で共通の消費税率
    tax_rate = 10

    # コンストラクタ
    # 商品名と価格を初期化する
    def __init__(self, name, price):
        self.name = name
        self.price = price

    # 税込み価格を取得するメソッド
    def get_total_price(self):

        # 商品価格 + 消費税を計算
        total_price = self.price + self.price * Product.tax_rate / 100

        # 小数を切り捨てて整数で返す
        return int(total_price)

    # 消費税率を変更するクラスメソッド
    @classmethod
    def set_tax_rate(cls, rate):

        # 0～100の範囲なら変更
        if rate >= 0 and rate <= 100:
            cls.tax_rate = rate

        # 範囲外ならエラーメッセージを表示
        else:
            print("消費税率は0~100の範囲で指定してください")

    # 現在の消費税率を取得するクラスメソッド
    @classmethod
    def get_tax_rate(cls):
        return cls.tax_rate