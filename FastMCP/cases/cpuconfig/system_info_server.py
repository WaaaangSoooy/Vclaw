from fastmcp import FastMCP
import psutil
import platform
import socket

mcp = FastMCP("System Info Server")

#获取系统信息
@mcp.tool()
async def get_system_info() -> dict:
    """
    获取系统信息
    """
    try:
        cpu_info = {
            "物理核心数": psutil.cpu_count(logical=False),
            "逻辑核心数": psutil.cpu_count(logical=True),
            "CPU使用率": f"{psutil.cpu_percent(interval=1):.2f}%",
            "型号": platform.processor() or "未知"
        }
        return cpu_info
    except Exception as e:
        return {"error": f"获取系统信息失败: {str(e)}"}
    
#获取内存信息
@mcp.tool()
async def get_memory_info()-> dict:
    """
    获取内存信息
    """
    try:
        memory = psutil.virtual_memory()
        memory_info = {
            "总内存": f"{memory.total / (1024 ** 3):.2f} GB",
            "已用内存": f"{memory.used / (1024 ** 3):.2f} GB",
            "可用内存": f"{memory.available / (1024 ** 3):.2f} GB",
            "内存使用率": f"{memory.percent:.2f}%"
        }
        return memory_info
    except Exception as e:
        return {"error": f"获取内存信息失败: {str(e)}"}

# 获取磁盘信息
@mcp.tool()
async def get_disk_info() -> dict:
    """
    获取磁盘信息
    """
    try:
        disks = []
        partitions = psutil.disk_partitions()
        for partition in partitions:
            try:
                usage = psutil.disk_usage(partition.mountpoint)
                disk_info = {
                    "挂载点": partition.mountpoint,
                    "文件系统类型": partition.fstype,
                    "总容量": f"{usage.total / (1024 ** 3):.2f} GB",
                    "已用容量": f"{usage.used / (1024 ** 3):.2f} GB",
                    "可用容量": f"{usage.free / (1024 ** 3):.2f} GB",
                    "使用率": f"{usage.percent:.2f}%"
                }
                disks.append(disk_info)
            except PermissionError:
                continue
            except Exception as e:
                continue
        return disks
    except Exception as e:
        return {"error": f"获取磁盘信息失败: {str(e)}"}
    
# 获取操作系统信息
@mcp.tool()
async def get_os_info() -> dict:
    """
    获取操作系统信息
    """
    try:
        os_info = {
            "系统": platform.system(),
            "版本": platform.version(),
            "发行版": platform.release(),
            "架构": platform.machine()
        }
        return os_info
    except Exception as e:
        return {"error": f"获取操作系统信息失败: {str(e)}"}
    
# 获取网络信息
@mcp.tool()
async def get_network_info() -> dict:
    """
    获取网络信息
    """
    try:
        # 获取主机名
        hostname = socket.gethostname()
        
        # 获取IP地址
        ip_address = []
        try:
            # 获取本机所有IP
            host_ip = socket.gethostbyname_ex(hostname)
            ip_address.append(host_ip)
        except:
            pass
        
        network_info = {
            "主机名": hostname,
            "IP地址": ip_address
        }
        return network_info
    except Exception as e:
        return {"error": f"获取网络信息失败: {str(e)}"}
    
# 组合获取所有系统信息
@mcp.tool()
async def get_all_system_info() -> dict:
    """
    获取所有系统信息
    """
    try:
        cpu_info = await get_system_info()
        memory_info = await get_memory_info()
        disk_info = await get_disk_info()
        os_info = await get_os_info()
        network_info = await get_network_info()

        return {
            "CPU信息": cpu_info,
            "内存信息": memory_info,
            "磁盘信息": disk_info,
            "操作系统信息": os_info,
            "网络信息": network_info
        }
    except Exception as e:
        return {"error": f"获取所有系统信息失败: {str(e)}"}
    
if __name__ == "__main__":
    mcp.run(transport="stdio")