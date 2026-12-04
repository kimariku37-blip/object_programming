# 抽象クラスを作るためのモジュールをインポート
from abc import ABC, abstractmethod


# 敵の共通機能をまとめた親クラス
# ABCを継承すると抽象クラスになる
class Enemy(ABC):

    # 敵の名前とHPを初期化
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp

    # 攻撃メソッド
    # 子クラスで必ず作らなければならない
    @abstractmethod
    def attack(self):
        pass

    # 敵の現在の状態を表示
    def show_status(self):
        print(f"名前：{self.name}")
        print(f"HP：{self.hp}")

    # ダメージを受ける処理
    def take_damage(self, damage):

        # HPからダメージ分を減らす
        self.hp -= damage

        # HPがマイナスにならないようにする
        if self.hp < 0:
            self.hp = 0

        print(f"{self.name}は{damage}のダメージを受けた！")


# スライムクラス
# Enemyクラスを継承している
class Slime(Enemy):

    # スライム専用の初期値を設定
    def __init__(self):
        super().__init__("スライム", 30)

    # スライムの攻撃
    def attack(self):
        print(f"{self.name}は体当たりした！")


# ドラゴンクラス
class Dragon(Enemy):

    # ドラゴン専用の初期値を設定
    def __init__(self):
        super().__init__("ドラゴン", 200)

    # ドラゴンの攻撃
    def attack(self):
        print(f"{self.name}は炎を吐いた！")


# ゴーレムクラス
class Golem(Enemy):

    # ゴーレム専用の初期値を設定
    def __init__(self):
        super().__init__("ゴーレム", 150)

    # ゴーレムの攻撃
    def attack(self):
        print(f"{self.name}は強力な一撃を繰り出した！")


# 敵オブジェクトをリストに格納
enemies = [Slime(), Dragon(), Golem()]

# リストの敵を1体ずつ取り出して処理
for enemy in enemies:

    # それぞれの敵の攻撃を実行
    # 同じ attack() でも敵ごとに処理が変わる（ポリモーフィズム）
    enemy.attack()

    # 40ダメージ与える
    enemy.take_damage(40)

    # 現在の状態を表示
    enemy.show_status()

    # 見やすくするために空行を表示
    print()