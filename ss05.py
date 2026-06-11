# 1. Kiểm tra số nguyên tố
import math
number = int(input("Nhập vào 1 số: "));
if (number < 2):
    print("Không phải số nguyên tố!");
else:
    is_prime = True;
    for i in range(2, int(math.sqrt(number)), 1):
        if (number % i == 0):
            print("Không phải số nguyên tố!");
            is_prime = False
            break;
    if is_prime == True:
        print("Là số nguyên tố!")
# 2. Tìm 30 số nguyên tố đầu tiên