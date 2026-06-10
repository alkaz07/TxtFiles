filename = "1.txt"

with open(filename, 'r') as f:
    s = f.readline()
    print(f'прочитана строчка, вот она: {s}')
    words = s.split(' ')
    print(f'разделили строчку, теперь у нас массив строчек. Вот он:{words}\n')
    # numbers = [int(w) for w in words]
    numbers = list(map(int, words))

print(numbers)

with open(filename, 'r', encoding='UTF-8') as f2:
    numbers2 = list(map(int, f2.readline().split(" ")))
print(numbers2)