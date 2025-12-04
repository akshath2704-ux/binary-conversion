def decimal_to_binary(n):
    binary = ''
    while n > 0:
        while n % 2 == 0 or n % 2 == 1:
            binary = str(n % 2) + binary
            n = n // 2
            break 
    return binary
decimal_num = int(input("Enter a decimal number: "))
print("Binary representation:", decimal_to_binary(decimal_num))