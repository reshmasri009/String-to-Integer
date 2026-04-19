
def myAtoi(s):
    i = 0
    n = len(s)
    sign = 1
    result = 0
    INT_MAX, INT_MIN = 2**31 - 1, -2**31

    
    while i < n and s[i] == " ":
        i += 1

    
    if i < n and (s[i] == "+" or s[i] == "-"):
        if s[i] == "-":
            sign = -1
        i += 1

    
    while i < n and s[i].isdigit():
        digit = int(s[i])

        
        if result > (INT_MAX - digit) // 10:
            return INT_MAX if sign == 1 else INT_MIN

        result = result * 10 + digit
        i += 1

    return sign * result

user_input = input("Enter a string: ")
print("Converted integer:", myAtoi(user_input))
