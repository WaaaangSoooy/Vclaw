my_openclaw/
├── src/                                # 核心源代码
│   ├── __init__.py
│   ├── main.py                         # 程序入口 (命令行/Web)
│   ├── agent/                          # 智能体核心 (决策+执行)
│   │   ├── __init__.py
│   │   ├── loop.py                     # 主循环 (调用模型, 处理工具调用)
│   │   └── context.py                  # 对话历史/状态管理
│   ├── tools/                          # 工具注册与路由 (核心)
│   │   ├── __init__.py
│   │   ├── registry.py                 # 注册表 (存放所有工具定义)
│   │   ├── executor.py                 # 执行器 (根据名称路由到函数)
│   │   └── base.py                     # 工具基类/装饰器
│   ├── plugins/                        # 插件系统 (未来扩展)
│   │   ├── __init__.py
│   │   ├── manager.py                  # 插件加载器
│   │   └── hooks.py                    # 生命周期钩子
│   └── security/                       # 安全与权限
│       ├── __init__.py
│       └── allowlist.py                # 工具白名单校验
├── skills/                             # 内置工具/技能 (独立存放)
│   ├── weather/
│   │   ├── __init__.py
│   │   └── main.py                     # get_weather 实现
│   ├── github/
│   │   ├── __init__.py
│   │   └── main.py                     # create_issue 等
│   └── browser/
│       ├── __init__.py
│       └── main.py                     # 网页操作工具
├── config/                             # 配置文件
│   ├── settings.yaml                   # 模型参数、API密钥
│   └── allowlist.yaml                  # 用户/群组工具权限
├── tests/                              # 单元测试
│   ├── test_loop.py
│   └── test_executor.py
├── logs/                               # 运行日志
├── requirements.txt                    # 依赖 (openai, pyyaml等)
└── README.md                           # 项目说明