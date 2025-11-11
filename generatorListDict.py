data =[]
for i in range (100):
    if i % 2 ==0:
        data.append(i)
print(data)
####Генератор списков - list comprehension
data2=[i for i in  range(100) if i%2==0]
print(data2)
#### dict comprehension

marks = {
    'genna':50,
    'alla':40,
    'bili':30
}
newMarks = [v for k,v in marks.items()]
print(newMarks)

import re 
my_str = 'gg34hhghjdjfj65jdjj69fjjg'
nums = re.findal('[9-0]')

# nums = []
# temp = ''
# for i in my_str:
#     if i.isdigit():
#         temp+=i
#     elif temp:
#         nums.append(int(temp))
#         temp =''
# if temp:
#     nums.append(int(temp))
# print(nums)