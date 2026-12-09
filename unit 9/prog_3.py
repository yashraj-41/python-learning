#   W.A.P TO PRINT TABLE FOLDER 1 TO 5
def tabble_print(n):
    # table ka finction banya 
    table = ""

    for i in range(1,11):
        table += f"{n} X {i} = {n*i}\n"
        # loop laga ke print kara 

    with open(f"tables/tables_{n}","w") as f:
        f.write(table)
        # file folder mai dala

for i in range(1,6):
    tabble_print(i)