from object_programming.lesson11.practice02.product import Product

# 現在設定されている消費税率を表示
# クラスメソッド(または静的メソッド)を呼び出している
print(f"現在の消費税率：{Product.get_tax_rate()}%")


# 商品オブジェクトを作成
product1 = Product("ハンバーガー", 500)
product2 = Product("ポテト", 300)
product3 = Product("ジュース", 200)


# 税率変更前の商品価格を表示
print("【変更前】")

# 税込み価格を表示
print(f"{product1.name}：{product1.get_total_price()}円")
print(f"{product2.name}：{product2.get_total_price()}円")
print(f"{product3.name}：{product3.get_total_price()}円")


# 消費税率を20%に変更
# クラス全体に影響する
Product.set_tax_rate(20)


# 税率変更後の商品価格を表示
print("【変更後】")

print(f"{product1.name}：{product1.get_total_price()}円")
print(f"{product2.name}：{product2.get_total_price()}円")
print(f"{product3.name}：{product3.get_total_price()}円")


# 不正な値(-10)を設定
# set_tax_rate内でエラーチェックされる想定
Product.set_tax_rate(-10)


# 現在の税率を確認
print(f"現在の消費税率：{Product.get_tax_rate()}%")