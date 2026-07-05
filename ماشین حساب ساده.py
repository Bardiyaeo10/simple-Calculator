
print("ماشین حساب float\n")
    
a = float(input("عدد اول را وارد کنید: "))
b = float(input("عدد دوم را وارد کنید: "))

print("\nعملیات:")
print("1 - جمع")
print("2 - تفریق")
print("3 - ضرب")
print("4 - تقسیم")

op = int(input("\nشماره عملیات را وارد کنید: "))

if op == 1:
    result = a + b
elif op == 2:
    result = a - b
elif op == 3:
    result = a * b
elif op == 4:
    if b == 0:
        result = "خطا: تقسیم بر صفر ممکن نیست!"
    else:
        result = a / b
else:
    result = "عملیات نامعتبر!"

print("\nنتیجه:", result)
