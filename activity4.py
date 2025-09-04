num=int(input("Enter a number: "))
original=num
count=0
temp=num
while temp>0:
    temp=temp//10
    count+=1
sum=0
temp=num
while temp>0:
    digit=temp%10
    sum+=digit**count
    temp=temp//10
if sum==original:
    print("The number is an armstrong number")
else:
    print("The number is not an armstrong number")
    