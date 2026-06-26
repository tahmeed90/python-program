def linear(list,target):
    for i in range(len(list)):
        if list[i] == target :
            return i
    return -1

result = linear([1,23,4433,443],443)

if result != -1 :
    print(result)
else :
    print("not found")