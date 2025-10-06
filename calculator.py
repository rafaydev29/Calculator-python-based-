print('add')
print('sub')
print('div')
print('mul')

calculation = input('enter your operation here:')
num1 = float(input('enter a 1st number:'))
num2 = float(input('enter a 2nd number:'))

if calculation == 'add':
    print("result",num1 + num2)
elif calculation == 'sub':
    print("result",num1 - num2)
elif calculation == 'mul':
    print("result",num1 * num2)
elif calculation == 'div':
    print("result",num1 / num2)
else :
    print("something went wrong")
