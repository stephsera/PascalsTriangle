num = int(input("Enter a number of rows: "))
arr = [[1]]

for i in range(1, int(num)):
    row = []
    for j in range(i + 1):
        if j == 0 or j == i:
            row.append(1)
        else:
            row.append(arr[i - 1][j - 1] + arr[i - 1][j])
    arr.append(row)

for row in arr:
    print(" ".join(map(str, row)).center((int(num)+1)*3))






