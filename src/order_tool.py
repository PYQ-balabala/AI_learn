orders = {"1001": "已发货",
          "1002": "运输中",
          "1003": "已签收",
          "1004": "已打包", 
          }
print("订单查询已启动")
while True:
    order_id = input("请输入订单号：")
    clean_order_id = order_id.strip()
    if clean_order_id == "q":
        print("已退出订单查询")
        break
    if clean_order_id == "":
        print("请补充订单号")
    elif len(clean_order_id) != 4 or clean_order_id.isdigit() == False:
        print("订单号应为四位数字")
    else:
        print(f"正在查询订单 {clean_order_id}")
        order_status = orders.get(clean_order_id, "查不到这个订单，请核对订单号")
        print(order_status)