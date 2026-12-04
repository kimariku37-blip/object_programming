# 各配送クラスをインポート
from object_programming.lesson11.practice04.normal_delivery import NormalDelivery
from object_programming.lesson11.practice04.express_delivery import ExpressDelivery
from object_programming.lesson11.practice04.store_pickup import StorePickup


# 配送方法のオブジェクトを作成
# すべて重量は5kg
deliveries = [
    NormalDelivery(5),
    ExpressDelivery(5),
    StorePickup(5)
]

# リストから1つずつ取り出して処理
for delivery in deliveries:

    # 配送情報を表示
    # 同じメソッドでも配送方法ごとに結果が変わる
    delivery.show_details()

    # 見やすくするため空行を表示
    print()