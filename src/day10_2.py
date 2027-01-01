list_A = ["1003", "1001"]
list_B = ["1002", "1001"]
res = list_A.extend(list_B)
print(list_A)
print(list_B)
print(res)
print(len(list_A))
if "1001" in list_A:
    print("订单1001存在")
else:
    print("订单1001不存在")
print(f"订单9999出现的次数是{list_A.count('9999')}")
if list_A.count("1001") > 1:
    print("订单1001存在重复")
if "1001" not in list_A:
    print(f"订单1001不存在")
else:
    print(list_A.index("1001"))
if "9999" not in list_A:
    print(f"订单 9999 不存在")
else:
    print(list_A.index("9999"))
alias = list_A
sample = list_A[:2]
print(alias)
print(sample)
print(alias is list_A)
print(sample is list_A)
list_A.clear()
print(list_A)
print(alias)
print(sample)
print(list_A is alias)
print(list_A is sample)