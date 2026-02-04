# этот урок это опрос по пройденным темам 
'''С помощью чего мы можем отсчитывать время?


Ответ: При помощи модуля/библиотеки Time'''


'''Что выведет программа?'''
# python can't read cyrillic symbols from TXT file
with open("answerToQuestion.txt", "r") as f:
    data = f.read()
    print("Answer is : ")
    print(data)



'''Ответ: Выдаст содержимое текстового файла'''


'''Что выведет программа?'''
a=[]
b=[]
for i in range(1,10):
    for j in range(1,10):
        a.append(i*j)
    b.append(a)
    a=[]
for c in b:
    print(c)



'''Ответ: Программа выведет таблицу умножения. Для каждого
числа свой список.'''


'''Чем отличается цикл For от цикла While?'''



'''Ответ: While работает пока что-либо не случится, for работает
определенное кол-во раз.'''


'''При помощи чего мы можем исключить ошибки?'''



'''Ответ: При помощи метода Try и except'''


'''В чём различие этих двух программ?'''
print("APP 1 =================================================")
x=0
while True:
    if x>=10:
        print("10!")
        break
    else:
        x=x+1
        print("x")
print("APP 2 =================================================")
''' эта версия не работает
y=0
while True:
    if y>10 and y<15:
        print("10!")
    elif y>16:
        break
    else:
        y=y+1
        print("y")
'''
y=0
while True:
    if y>15:
        break
    else:
        y+=1
        if y < 13:
            print("y")
    if y>12:
        print("10!")
'''Ответ: Программа слева напечатает 10! один раз, прежде чем
завершится, а правая напечатает 10! четыре раза.'''



'''При помощи чего мы можем получить значение из функции?
Может ли функция получать параметры на вход?'''




'''Ответ: При помощи метода Return. Может, их нужно указать в
скобках'''


'''Напиши программу, которая запрашивает у пользователя ввод
чисел и выводит их квадраты. Если пользователь вводит
отрицательное число, программа пропускает его и переходит к
следующей итерации.
Подсказка: Используйте continue'''

value = []
offset = 0
for i in range(10):
     integer = int(input(f"{i} Please insert value, example 67 : "))
     if integer < 0:
        print("You entered value that less than 0. Please enter value greater than 0.")
        offset += 1
        continue
     value.append(integer)
     print(f"The Square of given number {value[i - offset]} equals to {value[i - offset]* value[i - offset]}")
#other version
while True:
    number = int(input("Введите число (для завершения введите 0): "))
    if number < 0:
        print("Отрицательные числа пропускаются. ")
        continue
    square = number * number
    print(f"Квадрат числа {number}:{square}.")
