count = 0
def collatz_problam(num):
    global count

    count += 1
    if num < 1:
        print("The given nuber have to be a positive intger")
        return 0
        
    if num == 1:
        return count 
    elif num % 2 == 0:
        return collatz_problam(num/2)
    else:
        return collatz_problam(num*3+1)

print(collatz_problam(47))