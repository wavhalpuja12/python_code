
# local scope

def upgrade():
    k = 10
    print("local variable:",k)
upgrade()

# global scope
k = 10
def upgrade():
    
    print("variable inside the function:",k)
upgrade()
print("global variable:",k)


# global keyword
k = 10
def upgrade():
    global k
    k-=5
    print("variable inside the function:",k)
upgrade()
print("global variable:",k)
    