total_sum = 0 
while True:
    user_input = int(input("Enter a number(0 to exit): "))
    if user_input == 0:
        break
    else:
        total_sum += user_input
print(f"The total sum is {total_sum}")
    
