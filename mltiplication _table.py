
num = int(input("Enter a number: "))
end = int(input("Kati sammako table chaiyo: "))
i= 1
while True:
    if i == end + 1:
        break
    print(f"{num} x {i}={num*i}")
    i += 1