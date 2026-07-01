"""
1. 创建客户端
2. 获取工具，资源，prompt
3. 执行工具

"""

import asyncio
from fastmcp import Client

async def test():
    # 创建客户端并连接到服务器
    client = Client(
        transport="stdio",
    )
    
    async with client:
        # 1. 查看所有工具
        tools = await client.list_tools()
        print("📌 可用工具:")
        for tool in tools:
            print(f"  - {tool.name}: {tool.description}")
        
        # 2. 调用工具
        print("\n" + "="*50)
        print("调用 greet 工具:")
        result = await client.call_tool("greet", {"name": "Alice"})
        print(f"✅ 结果: {result}")

if __name__ == "__main__":
    asyncio.run(test())