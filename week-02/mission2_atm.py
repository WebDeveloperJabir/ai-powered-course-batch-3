import sys

total = 25000
PIN = 1234
pin_try = 2
t1000 = 0
t500 = 0

while True:
    pin = int(input("Enter the PIN: "))
    if pin != PIN:
        if pin_try == 0:
            print("0 Tries left. আপনার কার্ড আটকে গেছে 🔒")
            sys.exit()
        print(f"Wrong PIN. {pin_try} attempts left.")
        pin_try -= 1
        continue
    else :
        money = int(input("Deposit Money: "))
        while True:
            if money > total: 
                print(f"Can't deposit more than your total balance (Balance: {total})")
            elif money > 20000:
                print(f"Can't deposit more than 20000 (Balance: {total})")
            elif money % 500 != 0:
                print("৳500-এর গুণিতক দিন")
            else :
                break    
            money = int(input("Deposit Money again: "))
        total -= money
        while money != 0:
            if money >= 1000: 
                money -= 1000
                t1000 += 1
            elif money >= 500:
                money -= 500
                t500 += 1
    print(f"৳1000 × {t1000}টা, ৳500 × {t500}টা")
    yn = input("আরেকটা লেনদেন করবেন? (y/n) :") 
    if yn == 'n': sys.exit()
    elif yn == 'y': 
        money = 0
        t1000 = 0
        t500 = 0
        continue
    else :
        while yn != 'n':
            yn = input("আরেকটা লেনদেন করবেন? (y/n) :") 
    break 
