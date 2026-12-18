import sys


def is_greater_zero(x:int):
    if x < 1:
        print('Ошибка. Массив и длина пути должны быть больше 0')
        sys.exit(1)

def fullfill_arr(n:int, arr: list):
    for i in range(len(sys.argv)):
        arr.append(i+1)
    return arr

def next_step(pointer: int, step: int, round: int):
    return (pointer + step - 2) % round

if len(sys.argv) != 5:
    print('Ошибка. Введите 4 аргумента')
    sys.exit(1)

for i in sys.argv[1:]:
    is_greater_zero(int(i))

arr_in1, arr_in2 = [], []
arr_out1, arr_out2 = [1], [1]

fullfill_arr(sys.argv[1], arr_in1)
fullfill_arr(sys.argv[3], arr_in2)

flg1, flg2 = True, True

while flg1 or flg2:
    if flg1 == True:
        i = next_step(int(arr_out1[-1]), int(sys.argv[2]), int(sys.argv[1]))
        arr_out1.append(arr_in1[i])
        if arr_out1[-1] == 1:
            arr_out1.pop()
            flg1 = False
    if flg2 == True:
        i = next_step(int(arr_out2[-1]), int(sys.argv[4]), int(sys.argv[3]))
        print(i)
        arr_out2.append(arr_in2[i])
        if arr_out2[-1] == 1:
            arr_out2.pop()
            flg2 = False
print(arr_out1 + arr_out2)