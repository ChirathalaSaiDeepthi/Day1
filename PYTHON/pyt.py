'''a = int(input())
if a >= 18:
    if a > 50 :
        print("go to ground floor")
    else:
        print("go t0 first floor")
else:
    print("not eligible to vote")'''


'''a = (input("enter your name"))
if a[0]==a[len(a)-1]:
    print("lucky")
else:
    print("super lucky")'''


'''token = int(input())
brand = input()
if token == 10:
    print("chips")
elif token == 20:
    if brand == "m":
        print("maaja")
    elif brand == "S":
        print("sprite")
    else:
        print("inavalid brand")
else:
    print("invalid token")'''


'''a=input()
if a == a[::-1]:
    print("Palindrome")
else:
    print("Not palindrome")'''

'''n = input()

r_str=""
for i in range (len(n)-1, -1, -1):
    r_str += n[i]
print("is palindrome" if r_str == n else "Not palindrome")'''

#Prime number 

'''n=int(input())
c=0
for i in range(2,n):
    if n%i==0:
        c=c+1
        break
if c==0:
    print(n,"is prime..")
else:
    print(n,"is not a prime")'''

'''n= input()
is_palindrome = True
i=0
j=len(n)-1
while(i<=j):
    if n[i] == n[j]:
        i += 1
        j -= 1
    else:
        is_parlindrome = flase
        break
print("palindrome" if is_palindrome else "not palindrome")'''

'''n=int(input())
is_prime = True
for i in range(2,n):
    if n%i==0:
        is_prime = False
print("is a prime" if is_prime else "is not prime")'''

