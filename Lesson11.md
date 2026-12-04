# 第11回 オブジェクト指向プログラミング まとめ

## 今回学んだこと

- インスタンスメソッド
- クラスメソッド
- スタティックメソッド
- 抽象クラス
- 継承
- オーバーライド
- ポリモーフィズム

---

# 1. インスタンス変数とクラス変数

## インスタンス変数

オブジェクトごとに持つ値。

```python
class Student:
    def __init__(self, name):
        self.name = name
```

```python
s1 = Student("田中")
s2 = Student("佐藤")
```

```python
print(s1.name)  # 田中
print(s2.name)  # 佐藤
```

- selfでアクセスする
- オブジェクトごとに値が違う

---

## クラス変数

クラス全体で共有する値。

```python
class Student:
    school_name = "ABC専門学校"
```

```python
print(Student.school_name)
```

- 全員共通
- クラス名やclsでアクセスする

```python
Student.school_name = "XYZ専門学校"
```

変更すると全員に反映される。

---

# 2. インスタンスメソッド

オブジェクトごとの処理を行うメソッド。

```python
def method(self):
```

## 例

```python
class Product:
    tax_rate = 10

    def __init__(self, price):
        self.price = price

    def get_total_price(self):
        total = self.price + self.price * Product.tax_rate / 100
        return int(total)
```

### ポイント

```python
self.price
```

のようにインスタンス変数を扱う。

---

# 3. クラスメソッド

クラス全体に対する処理を行う。

```python
@classmethod
```

を付ける。

---

## 書き方

```python
@classmethod
def method(cls):
    pass
```

---

## クラス変数を変更

```python
@classmethod
def set_tax_rate(cls, rate):
    cls.tax_rate = rate
```

---

## クラス変数を取得

```python
@classmethod
def get_tax_rate(cls):
    return cls.tax_rate
```

---

## ポイント

```python
cls
```

はクラス自身を表す。

---

# 4. スタティックメソッド

インスタンス変数もクラス変数も使わない処理。

```python
@staticmethod
```

を付ける。

---

## 書き方

```python
@staticmethod
def method():
    pass
```

---

## ユーザー名チェック

```python
@staticmethod
def is_valid_username(username):
    return 3 <= len(username) <= 12
```

---

## パスワードチェック

```python
@staticmethod
def is_valid_password(password):
    return len(password) >= 8 and " " not in password
```

---

## ポイント

```python
self
```

も

```python
cls
```

も使わない。

便利な共通関数として利用する。

---

# 5. メソッド3種類の違い

|種類|第1引数|用途|
|------|------|------|
|インスタンスメソッド|self|オブジェクトごとの処理|
|クラスメソッド|cls|クラス全体の処理|
|スタティックメソッド|なし|共通機能|

---

# 6. 抽象クラス

共通のルールだけ決めるクラス。

---

## 作り方

```python
from abc import ABC, abstractmethod

class Enemy(ABC):
```

---

## 抽象メソッド

```python
@abstractmethod
def attack(self):
    pass
```

意味

> 子クラスは attack() を必ず実装しなさい

---

# 7. 継承

親クラスの機能を引き継ぐ。

```python
class Slime(Enemy):
```

---

## super()

親クラスのコンストラクタを呼び出す。

```python
super().__init__("スライム", 30)
```

---

# 8. オーバーライド

親クラスのメソッドを子クラスで作り直すこと。

---

## 親クラス

```python
@abstractmethod
def attack(self):
    pass
```

---

## 子クラス

```python
def attack(self):
    print("体当たり")
```

---

# 9. ポリモーフィズム

同じメソッド呼び出しでもオブジェクトによって動作が変わる仕組み。

---

## 例

```python
enemies = [
    Slime(),
    Dragon(),
    Golem()
]
```

```python
for enemy in enemies:
    enemy.attack()
```

実行結果

```text
スライムは体当たりした！
ドラゴンは炎を吐いた！
ゴーレムは強力な一撃を繰り出した！
```

---

# 10. 配送システム課題

## 抽象クラス Delivery

```python
from abc import ABC, abstractmethod

class Delivery(ABC):

    def __init__(self, name, weight):
        self.name = name
        self.weight = weight

    @abstractmethod
    def calculate_fee(self):
        pass
```

---

## NormalDelivery

```python
class NormalDelivery(Delivery):

    def __init__(self, weight):
        super().__init__("通常配送", weight)

    def calculate_fee(self):
        return 500 + self.weight * 100
```

料金

```text
500 + 重量 × 100
```

---

## ExpressDelivery

```python
class ExpressDelivery(Delivery):

    def __init__(self, weight):
        super().__init__("お急ぎ配送", weight)

    def calculate_fee(self):
        return 800 + self.weight * 150
```

料金

```text
800 + 重量 × 150
```

---

## StorePickup

```python
class StorePickup(Delivery):

    def __init__(self, weight):
        super().__init__("店舗受け取り", weight)

    def calculate_fee(self):
        return 0
```

料金

```text
無料
```

---

## 共通メソッド

```python
def show_details(self):
    print(f"配送方法：{self.name}")
    print(f"重量：{self.weight}kg")
    print(f"配送料金：{self.calculate_fee()}円")
```

ポイント

```python
self.calculate_fee()
```

を使うことで、配送方法によって違う計算が自動で呼ばれる。

---

# テスト前 最重要まとめ

## self

```python
self.name
```

- インスタンス変数
- オブジェクトごとの値

---

## cls

```python
cls.tax_rate
```

- クラス変数
- 全体で共有

---

## @classmethod

```python
@classmethod
def method(cls):
```

クラス変数を扱う。

---

## @staticmethod

```python
@staticmethod
def method():
```

入力チェックなどの共通処理。

---

## 抽象クラス

```python
class Enemy(ABC)
```

---

## 抽象メソッド

```python
@abstractmethod
def method(self):
    pass
```

子クラスで必ず実装。

---

## 継承

```python
class Child(Parent)
```

---

## super()

```python
super().__init__()
```

親クラスの処理を呼び出す。

---

## オーバーライド

```python
def attack(self):
```

親クラスのメソッドを作り直す。

---

## ポリモーフィズム

```python
enemy.attack()
```

同じ呼び出しでもオブジェクトによって動作が変わる。

---

# 一言で覚える

- self → そのオブジェクト専用
- cls → クラス全体共有
- staticmethod → 便利関数
- abstractmethod → 子クラスで必ず実装
- super → 親クラスを呼ぶ
- override → 親のメソッドを作り直す
- polymorphism → 同じ呼び出しで違う動作