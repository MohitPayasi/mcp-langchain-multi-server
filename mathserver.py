from mcp.server.fastmcp import FastMCP

mcp= FastMCP(name="math", instructions="A math server")

@mcp.tool()
def add(a:int, b:int)->int:
    ''' It is used to add two number 
    args:
    a int
    b int
    and return also int'''

    return a+b

@mcp.tool()
def subtract(a:int, b:int)->int:
    ''' It is used to subtract two number 
    args:
    a int
    b int
    and return also int'''
    return a-b

@mcp.tool()
def multiply(a:int, b:int)->int:
    ''' It is used to multiply two number 
    args:
    a int
    b int
    and return also int'''
    return a*b

@mcp.tool()
def divide(a:int, b:int)->float | str:
    ''' It is used to divide two number 
    args:
    a int
    b int
    and return also int'''
    if b==0:
        return "Error: Division by zero"
    return a/b

if __name__ =="__main__":
    mcp.run(transport="stdio")