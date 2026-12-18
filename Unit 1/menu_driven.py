# Build a multi-option console program using while, for,
# and if-elif-else that accepts numeric input (with explicit
# type casting and validation) to perform: (a) Prime factors &
# prime check, (b) Armstrong & Palindrome verification, (c)
# GCD/LCM calculation using operators, and (d) A nested-loop
# numeric pyramid pattern. Use continue to re-prompt
# invalid choices, pass as a placeholder for a future option,
# and break to exit.

while True:
    print("\n----- MAIN MENU -----")
    print("1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("6. Exit")
    try:
        ch=int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input! Enter a number.")
        continue
    if ch==1:
        n=int(input("Enter a number: "))
        if n<2:
            print("Enter number greater than 1")
            continue
        num=n
        print("Prime Factors:", end=" ")
        for i in range(2,n + 1):
            while n%i==0:
                print(i, end=" ")
                n //= i
        print()
        if num > 1:
            prime=True
            for i in range(2,int(num ** 0.5) + 1):
                if num%i==0:
                    prime=False
                    break
            if prime:
                print("Prime Number")
            else:
                print("Not a Prime Number")

    elif ch==2:
        n=int(input("Enter a number: "))
        if n<0:
            print("Enter a positive number")
            continue
        num=n
        s=0
        digits=len(str(n))
        while n>0:
            d=n % 10
            s+=d**digits
            n//=10
        if s==num:
            print("Armstrong Number")
        else:
            print("Not Armstrong")
        rev=0
        n=num
        while n>0:
            rev=rev*10+n%10
            n//=10
        if rev==num:
            print("Palindrome Number")
        else:
            print("Not Palindrome")

    elif ch==3:
        a=int(input("Enter first number: "))
        b=int(input("Enter second number: "))
        if a==0 or b==0:
            print("Enter non-zero numbers")
            continue

        x, y = abs(a), abs(b)

        while y:
            x, y = y, x % y

        gcd = x
        lcm = abs(a * b) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif ch == 4:
        rows = int(input("Enter number of rows: "))

        if rows <= 0:
            print("Enter positive rows")
            continue

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif ch == 5:
        pass

    elif ch == 6:
        print("Program Terminated!")
        break

    else:
        print("Invalid choice!")
        continue
