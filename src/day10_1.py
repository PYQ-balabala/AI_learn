orders = ["1001", "1002", "9999"]
print(orders)
print(len(orders))
orders.insert(1, "1004")
print(orders)
print(len(orders))
orders[1] = "1003"
print(orders)
print(len(orders))
orders.remove("9999")
print(orders)
print(len(orders))
res = orders.pop()
print(f"被删除的订单号: {res}")
print(orders)
print(len(orders))
del orders[0]
print(orders)
print(len(orders))