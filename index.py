# Вывод  и вывод (input, print)
# переменные = хранить любой тип данных и работать  с ней 
# name = "var"
# операторы сравнения > 
# Ариф сравнения 
# Условные операторы 
# циклы 
# for - для ,while - пока 
# for - перебирает то что ему дали


# n = 0 
# while n < 0:
#     print(n, "Hello")
#     n += 1 
 
# ListPass = ('Gena':'Qwery')спи
# login = input ("Введите логин: ")
# n = 1
# if login in ListPass:
#     while n < 3 :
#         password = input (Введите пароль)
#         if password == ListPass[login]:
#             print("Успешно")
#         else:
#             print(f"Неправильно пароль,попыток {n} из 3х")
#             n += 1 
#     print("Захлдите через 5 минут")
# else:
#     print("not user")


# исключение try except
# индексы  012345
# срезы [start:stop:step]
# методы :
#     str - строк - .lower() . upper()
#     dict - словари - .keys() . values()
#     list - списки .append() .remove() .pop() .reverse()
#     set - множества .remove() . add() .pop()

# Тернарный операторы
# List comprehension - генератор списков
# chislo = (i for i in range() if i % 2 ==0)
# print(chislo)

# Работа с файлами
# r w a x b rb wb

# функции
#     встроенные 
#         print input type len map filter
#     пользовательские
#         lambda - анонимные функции,функци без имени
#         def - именем и возможно с параметрами или без

# ООР - ООП - обекто ориетированное програмирование 
class Student:
    def __init__(self,fullname,age,group): # конструктор
        self.fullname = fullname # Атрибут класса
        self._age = age 
        self._group = group

    def info (self): #Метод класса
        return self.fullname

s = Student()  