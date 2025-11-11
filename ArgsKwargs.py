# *args, **kwargs
# * arguments
def add(*args):
    print(args)

add(7,8,5,6,7,89)
a = [5,6,7,8,9]
b = [1,2,*a,3,4]
print(b)

def sum2(*args):
    total = 0 
    for n in args:
        total +=n
    print(f"Сумма:{total}")
sum(2,3,4,5,6,7,3,4,)

def printScore(student,*args):
    print(f"Имя:{student}")
    for csc in args:
        print(sc,end=',')
    
printScore("Mao",2,3,4,2)

# **kwargs KEYWORD ARGUMENTS - DICT {KEY:VALUE}
def show(**kwargs):
    for k,v in kwargs.items():
        print(f"{k}:{v}")

show(name="Mao", age = "17", birgh="12.12.2000", city="Manas")


def pets(owner,**kwargs):
    print(f"Хозяин: {owner}")
    for k,v in kwargs.items():
        print(k,v)

pets('Denis', dog = "Aijan")

#Комбинация
# I) Оператор **kwargs нельзя писать до *args,есил сделаете то будет ошибка
# II) мы конечно же можем писать не только *args  и **kwargs ,но 



def demo(a,*args,**kwargs):
    print("a =",a)
    print("kwargs=",kwargs)
demo(4,8,9,7,0,6,8, age = 76, hobbi="playing", phone ="Iphone")
