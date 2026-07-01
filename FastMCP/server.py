from fastmcp import FastMCP

'''
1. 创建fastmcp的实例
2. 创建函数，添加文档
3. @mcp.tool
4. 运行服务器
'''

mcp = FastMCP()


@mcp.tool
def multiply(a:float,b:float) -> float:
    """
    计算两个数的乘积

    args:
        a: 第一个数
        b: 第二个数
    return:float
        两个数的乘积
    """
    return a * b

@mcp.tool(
    name="add",
    description="计算两个数的和",
    tags=["math", "addition"],
)
def add(a:float,b:float) -> float:
    """
    计算两个数的和

    args:
        a: 第一个数
        b: 第二个数
    return:float
        两个数的和
    """
    return a + b

@mcp.tool()
def subtract(a:float,b:float) -> float:
    """
    计算两个数的差

    args:
        a: 第一个数
        b: 第二个数
    return:float
        两个数的差
    """
    return a - b

@mcp.tool()
def divide(a:float,b:float) -> float:
    """
    计算两个数的商

    args:
        a: 第一个数
        b: 第二个数
    return:float
        两个数的商
    """
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b

if __name__ == "__main__":
    mcp.run() # stdio模式运行