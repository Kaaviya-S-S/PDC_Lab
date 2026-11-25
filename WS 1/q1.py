import threading
import copy

matrix = [
    [45, 7, 9, 35],
    [12, 85, 16, 3],
    [42, 20, 72, 88],
    [55, 79, 69, 77]
]

def print_matrix(m):
    for row in m:
        print(row)
    print()

def sort_rows(matrix):
    for i in range(len(matrix)):
        if i%2 == 0:  # even row
            matrix[i].sort(reverse=True)
        else:         # odd row
            matrix[i].sort()

def sort_columns(matrix):
    for j in range(len(matrix[0])):
        col = [matrix[i][j] for i in range(len(matrix))]
        col.sort()  
        for i in range(len(matrix)):
            matrix[i][j] = col[i]

if __name__ == '__main__':
    print('Initial matrix:')
    print_matrix(matrix)

    while True:
        previous = copy.deepcopy(matrix)

        thread_row = threading.Thread(target=sort_rows, args=(matrix,))
        thread_row.start()
        thread_row.join()
        print('After Row Sort:')
        print_matrix(matrix)
       
       
        if matrix == previous:
            print('Process ended as matrix content is the same.')
            break


        thread_col = threading.Thread(target=sort_columns, args=(matrix,))
        thread_col.start()
        thread_col.join()
        print('After Column Sort:')
        print_matrix(matrix)

        if matrix == previous:
            print('Process ended as matrix content is the same.')
            break

