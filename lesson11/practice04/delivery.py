# 抽象クラスを作るためのモジュールをインポート
from abc import ABC, abstractmethod


# 配送サービスの親クラス（抽象クラス）
class Delivery(ABC):

    # 配送方法名と荷物の重量を初期化
    def __init__(self, name, weight):
        self.name = name
        self.weight = weight

    # 配送料金を計算する抽象メソッド
    # 子クラスで必ず実装しなければならない
    @abstractmethod
    def calculate_fee(self):
        pass

    # 配送情報を表示する共通メソッド
    def show_details(self):

        # 配送方法を表示
        print(f"配送方法：{self.name}")

        # 重量を表示
        print(f"重量：{self.weight}kg")

        # calculate_fee()を呼び出して料金を表示
        print(f"配送料金：{self.calculate_fee()}円")