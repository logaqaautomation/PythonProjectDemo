# 0 to 34 => Fail
# 35 to 59 => Second class
# 60 to 89 => First Class
# 90 to 100 => Distinction

mark = int(input('enter mark: '))

if mark>=0 and mark<=34:
    print('Fail')
    print('Study Well')
elif mark>=35 and mark<=59:
    print('Second class')
    print('Aim for fist class')
elif mark>=60 and mark<=89:
    print('First class')
    print('Aim for distinction')
elif mark>=90 and mark<=100:
    print('Distinction')
    print('well done - keep it up')
else:
    print('invalid mark')
    print('Enter a valid mark')


# if ladder