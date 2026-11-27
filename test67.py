def is_prime(number):
    if number <=1:
        return False
    divisor = 2
    while divisor < number :
        if number%divisor==0 :
             return False
        divisor+=1

    return True
def main():
    #assert is_prime(676767) == True , "sixSEVENsixSEVENsixSEVEN IS NOT A PRIME NUMBER DAHH"
    num = int(input("enter a number:"))
    if is_prime(num):
        print(f"{num}, is a prime number")
    else:
        print(f"{num},is not a prime number")
main()

