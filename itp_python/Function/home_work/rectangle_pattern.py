#Print rectangle pattern using for loop (*)
def rectangle(rows, cols):
    for i in range(rows):
        for j in range(cols):
            print("*", end=" ")
        print()


rectangle(4, 6)
