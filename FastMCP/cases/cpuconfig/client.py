import asyncio
from fastmcp import Client
from fastmcp.client.transports import StdioTransport

transport = StdioTransport(
    command = "python",
    args = ["system_info_server.py"],
)

async def main():
    async with Client(transport) as client:

        tools = await client.list_tools()

        result = await client.call_tool("get_all_system_info")
        
        info = result.content[0].text
        print(type(info))
        print("📌 系统信息:") # str
        """
        for key, value in info.items():
            print(f"{key}:")
            for sub_key, sub_value in value.items():
                print(f"  - {sub_key}: {sub_value}")"""
asyncio.run(main())