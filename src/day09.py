order_ids = ["1001", "1002", "9999", ""]
count = 0
for order_id in order_ids:
    if len(order_id) == 4 and order_id.isdigit():
        count += 1
        print(f"订单号: {order_id}, 格式有效")
    else:
        print(f"订单号: {order_id}, 格式无效")
print(f"格式有效的订单号共 {count} 个")