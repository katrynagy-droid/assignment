#plan
#enter first number
#enter operater
#enter second number
#calculate result
#print result
while True:
    a=float(input('enter first number:'))
    op=input('enter operator(+,-,*,/,**):')
    b=float(input('enter second number:'))
    if op=='+':
        result=a+b
        print('ans:',result)
    elif op=="-":
        result=a-b
        print('ans:',result)
    elif op=='*':
        result=a*b
        print('ans:',result)
    elif op=='**':
        result=a**b
        print('ans:',result)
        if b==0:
            print('ans=1')
        elif b==1:
            print('ans=a')
    elif op=='/':
        if b==0:
            print('ans; error')
        elif a==0:
            print('ans=0')
        else:
            result=a/b
            print('ans:',result)
    else:
        print('invalid operator')
        

            
