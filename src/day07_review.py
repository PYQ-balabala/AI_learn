orders = {"1001": "已发货",
          "1002": "运输中",
          "1003": "已签收",
          "1004": "已打包"
    }
print("查询订单系统启动")
while True:
    order_id = input("请输入订单号: ").strip()
    if order_id == "q":
        print("退出查询订单系统")
        break
    elif order_id == "":
        print("请补充订单号")
    elif len(order_id) != 4 or order_id.isdigit() != True:
        print("订单号应该是4位数字")
    else:
        status = orders.get(order_id, "查询不到该订单")
        print(status)
    