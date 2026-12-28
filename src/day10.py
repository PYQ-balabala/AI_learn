orders = {}
orders["1001"] = "已发货"
orders["1002"] = "运输中"
orders["1003"] = "已签收"
orders["1004"] = "已打包"
print(f"订单1002的状态是：{orders['1002']}")
orders["1004"] = "已发货"
print(orders)
orders["1004"] = "已打包"
print(orders)