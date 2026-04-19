String to Integer
#ALGORITHM FOR myAtoi:
-ignore white spaces
-check for optional signs(+,-)
-read digits until non-digit character is found
-if no digits are found,return 0
-clamp the integer within 32 bit signed int range

min=-2**31
max=2**31 - 1
#COMPLEXITY:
TIME=O(n)
SPACE=O(1)
