# Декораторы добавляют функциональность в существующий код 
# декокартор - это паттрен программирования ,который позволяет добавлять новый функционал к нашей существуйщей цунции

# функции это обьект 
def great():
    print("Привет")

Hello = great
Hello()

def shout(text):
    return text.upper()

def shisper(text):
    return text.lower()

def speak(func):
    message = func("Hello PCS-2024")
    print(message)

speak(shout)
speak(whisper)


def inc(x):
    return x+1

def dec (x):
    return x-1

def operate(func,x):
    result = func(x)
    return result

print(operate(inc,6))
print(operate(dec,8))

######
def oute():
    def inner():
        print("Я функция внутри")
    return inner

# oute - возвращает другую функцию    
newFunc = oute()
newFunc()

def before_after(func):
    def wrapper():
        print("Перед вызовом")
        func()
        print("После вызова")
    return wrapper

@before_after # декоратор
def say_Hi():
    print("Привет друг")

say_Hi()
 

#№№№№№№3
def logger(func):
    def wrapper (*args,**kwargs):
        print(f"Вызов функции {func.__name__} с аргументами {args} {kwargs}")
        result = func (*args,**kwargs)
        print(f"Резултат: {result}")
        return result
    return wrapper

@logger
def add(*args,**kwargs):
    return sum(args) + sum(kwargs.values())

add (5,10,15)

# @property - это встроенный декоратор
    # getter
    # setter
    # delleter
# позволяет нам обращаться к методу как к обычному полю атрибута
class Circle:
    def __init__(self,radius):
        self._radius = radius

    def get_area(self):
        return 3.14 * self._radius **2
    
c = Circle(5)
print(c.get_area())

####### с декоратором property
class Person:
    def __init__(self,name):
        self._name = name

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self,value):
        print("Сеттер сработал")
        if not isinstance(value,str): # проверяет,не явл ли value стр
            raise ValueError ("Имя дожлно быть строкой")
        self._name = value

    @name.deleter()
    def name (self):
        print("Имя удалено")
        del self._name



p = Person("Aijan")
p.name = "Denis"
print(p.name)