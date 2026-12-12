h=1
words=[]
n=input('Введите строку: ')
while n!='0':
    h+=1
    words.append(n)
    n=input('Введите строку: ')
    print('Когда закончите, введите 0')
words.sort(key=lambda s: (len(s), s))

print(f'Ваш отсортированный список: {words}')