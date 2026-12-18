import sys

def read_file(file_name: str, lst: list):
    with open(file_name, "r", encoding="utf-8") as f:
        for line in f:
            lst.append(line.strip())
    return lst

def minimum(x1: int, x2: int):
    if x1 <= x2:
        return x1
    else:
        return x2

if len(sys.argv) != 2:
    print('Ошибка. Необходимо ввести ровно один аргумент')
    sys.exit(1)

arr = []
read_file(sys.argv[1], arr)
if len(arr) < 2:
    print('Ошибка. В файле должно быть минимум два числа')
    sys.exit(1)
dist = [0] * len(arr)


for i in range(len(arr)):
    if i == 1:
        m = dist[0]
    elif i > 1:
        m = minimum(int(m), dist[i-1])
    for j in range(i+1,len(arr)):
        d = abs(int(arr[i]) - int(arr[j]))
        dist[i] += d
        dist[j] += d

m = minimum(int(m),dist[-1])

if m > 20:
    print("20 ходов недостаточно для приведения всех элементов массива к одному числу")
else:
    print(m)
