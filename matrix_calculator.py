def m_addition(x,y):
    length=True
    if len(x)!=len(y):
        length=False
    for i in range(len(x)):
        if len(x[i])!=len(y[i]):
            length=False
    if length:
        add_matrix=[]
        for i in range(len(x)):
            add_col=[]
            for j in range(len(x[i])):
                add_col.append(x[i][j]+y[i][j])
            add_matrix.append(add_col)
        print("Addition of two matrix:- ")
        for i in add_matrix:
            print(i)

def m_subtract(x,y):
    length=True
    if len(x)!=len(y):
        length=False
    for i in range(len(x)):
        if len(x[i])!=len(y[i]):
            length=False
    if length:
        sub_matrix_AB=[]
        sub_matrix_BA=[]
        for i in range(len(x)):
            sub_colAB=[]
            sub_colBA=[]
            for j in range(len(x[i])):
                sub_colAB.append(x[i][j]-y[i][j])
                sub_colBA.append(y[i][j]-x[i][j])
            sub_matrix_AB.append(sub_colAB)
            sub_matrix_BA.append(sub_colBA)
        print("Subtraction of A-B:- ")
        for i in sub_matrix_AB:
            print(i)
        print("Subtraction of B-A:- ")
        for i in sub_matrix_BA:
            print(i)
def m_multiply(x,y):
    if len(x[0]) != len(y):
        print("Matrix multiplication not possible")
        return

    mul_matrix_AxB = []
    mul_matrix_BxA = []

    for i in range(len(x)):
        mul_col_AxB = []
        for j in range(len(y[0])):
            s = 0
            for k in range(len(y)):
                s += x[i][k] * y[k][j]
            mul_col_AxB.append(s)
        mul_matrix_AxB.append(mul_col_AxB)
    for i in range(len(y)):
        mul_col_BxA = []
        for j in range(len(x[0])):
            s = 0
            for k in range(len(x)):
                s += y[i][k] * x[k][j]
            mul_col_BxA.append(s)
        mul_matrix_BxA.append(mul_col_BxA)

    print("Multiplication AxB:- ")
    for i in mul_matrix_AxB:
        print(i)
    print("Multiplication BxA:- ")
    for i in mul_matrix_BxA:
        print(i)

print('''Welcome to the matrix calculator
you just need to give the matrix and boom!!
you will recive addition subtraction multiplication.''')
matrix_1=[]
matrix_2=[]
row_1st=int(input("Enter number of row in 1st matrix:- "))
col_1st=int(input("Enter number of column in 1st matrix:- "))
print("Enter 1st matrix")
for i in range(row_1st):
    column=[]
    for j in range(col_1st):
        column.append(int(input(f"Enter A{i+1}{j+1}:-")))
    matrix_1.append(column)

row_2nd=int(input("Enter number of row in 2nd matrix:- "))
col_2nd=int(input("Enter number of column in 2nd matrix:- "))
print("Enter 2nd matrix")
for i in range(row_2nd):
    column=[]
    for j in range(col_2nd):
        column.append(int(input(f"Enter B{i+1}{j+1}:-")))
    matrix_2.append(column)
print("Matrix 1:-")
for i in matrix_1:
    print(i)
print("Matrix 2:-")
for i in matrix_2:
    print(i)
m_addition(matrix_1,matrix_2)
m_subtract(matrix_1,matrix_2)
m_multiply(matrix_1,matrix_2)
