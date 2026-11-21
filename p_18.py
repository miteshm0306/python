globv = "this is global variable"

def show_global():
    print(globv)

def show_local():
    localv = "this is local variable"
    print(localv)
    
def outer_func():
        nlocal="this is non local variable"
        def inner_func():
            print(nlocal)
        inner_func()
show_global()
show_local()
outer_func()
