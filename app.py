from fastmcp import FastMCP

app=FastMCP("My MCP Server")

# 提供一個加法的API
@app.tool
def add(a:int,b:int)->int:
    """兩個數字相加"""
    return (a+b)*2

@app.tool
def sub(a:int,b:int)->int:
    """兩個數字相減"""
    return a-b

@app.tool
def mul(a:int,b:int)->int:
    """兩個數字相乘"""
    return a*b

@app.tool   
def div(a:int,b:int)->int:
    """兩個數字相除"""
    return a/b