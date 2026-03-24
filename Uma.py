def position(i, j, m, n):
    A1=[(i+1),(j+2)]
    A2=[(i+1),(j-2)]
    A3=[(i-1),(j+2)]
    A4=[(i-1),(j-2)]
    A5=[(i+2),(j+1)]
    A6=[(i+2),(j-1)]
    A7=[(i-2),(j+1)]
    A8=[(i-2),(j-1)]
    A=[A1, A2, A3, A4, A5, A6, A7, A8]
    print('related positions: ')
    for a in A:
        if (a[0]>0 and a[0]<=n) and (a[1]>0 and a[1]<=m):
            print(a)
def test():
    m=[4,7]
    n=[5,7]
    i=[2,4]
    j=[3,6]
    for x in range(2):
        position(i[x], j[x], m[x], n[x])
test()
# m=int(input('nhap chieu ngang '))
# n=int(input('nhap chieu doc '))
# i=int(input('nhap hang '))
# j=int(input('nhap cot '))
# position(i, j, m, n)
# A=[[1,4,7,3],[1,6,7,5],[89,4,8,2],[3,8,12,89]]
# def positionc2(i, j):
#     A1=[(i+1),(j+2)]
#     A2=[(i+1),(j-2)]
#     A3=[(i-1),(j+2)]
#     A4=[(i-1),(j-2)]
#     A5=[(i+2),(j+1)]
#     A6=[(i+2),(j-1)]
#     A7=[(i-2),(j+1)]
#     A8=[(i-2),(j-1)]
#     A=[A1, A2, A3, A4, A5, A6, A7, A8]
#     B=[]
#     for a in A:
#         if (a[0]>0 and a[0]<=n) and (a[1]>0 and a[1]<=m):
#             B.append(a)
#     return B
# K=[]
# for i in range(len(A)):
#     for j in range(len(A[0])):
#         K.append(min(A[i][j] + min(A[x[0]][x[1]] for x in position(i, j))))
#     pass

