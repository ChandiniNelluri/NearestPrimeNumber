list1 =["ccc","a","bb","dddd"]
dict={}
list2=[]
for word in list1:
    count=0
    for char in word:
        count+=1
    dict[count]=word
    count2=0
for i in dict:
    count2+=1
for i in range(1,count2+1):
    list2+=[dict[i]]
print(list2)
