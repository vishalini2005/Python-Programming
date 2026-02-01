def myMax(list):
    print('Largest element is : ',max(list))
list1 = []
num = int(input('Enter the number of elements in a list:'))
for i in range(1, num+1):
    ele= int(input('Enter elements:'))
    list1.append(ele)
myMax(list1)