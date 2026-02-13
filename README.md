项目简介
本工具面向产线标定工站（SLAM、OM、DISPLAY、EYE Tracking、PSensor、IMU等）的日常日志分析需求，实现自动化错误统计、错误详情提取、传感器分类及日报生成等功能。旨在替代人工翻阅日志的繁琐工作，帮助产线工程师、算法工程师快速定位标定失败原因，提升问题排查效率。



✨ 功能特性
✅ 批量日志扫描：自动读取指定文件夹下所有符合命名规则的日志文件

✅ 错误次数统计：统计每个工站日志中的 [ERROR] 出现次数，输出 CSV 日报

✅ 工站智能识别：兼容新旧两种文件名格式（工站名_日期.log 或 特征_工站_日期.log），自动映射标准工站名称

✅ 错误详情提取：提取每一条错误的时间戳、错误描述，并通过关键词匹配自动标记传感器类型（Camera/IMU/Display/PSensor/Eye Tracking 等）

✅ 日期自动过滤：只处理当天（系统日期）的日志文件，避免旧数据干扰

✅ 编码容错：自动尝试 UTF-8 / GBK，完美兼容 Windows 工控机与 Linux 服务器

✅ 多格式输出：CSV 日报（Excel 可直接打开）、Excel 错误详情报表

✅ 模拟数据生成：附带脚本可快速生成带日期的测试日志文件，便于调试与演示

🛠️ 技术栈
Python 3.7+：核心语言

re：正则表达式提取时间、错误描述

glob / os：批量文件遍历

csv：写入标准日报

pandas + openpyxl：生成带格式的 Excel 错误详情表

datetime：动态获取系统日期

argparse（扩展版）：支持命令行参数（可选）

📂 项目结构
text
production-calibration-log-analyzer/
│
├── logs/                     # 存放原始日志文件的文件夹（自动创建）
├── count_error.py           # 统计错误次数，生成日报（CSV）
├── error_details.py         # 提取错误详情，生成Excel报表
├── generate_logs_with_date.py  # [可选] 生成带日期的模拟日志文件
├── README.md                # 项目说明文档
├── requirements.txt         # 依赖包列表
└── 输出示例/                # 存放生成的示例报表（截图/文件）
🚀 快速开始
1. 克隆或下载本项目
bash
git clone https://github.com/your-username/production-calibration-log-analyzer.git
cd production-calibration-log-analyzer
2. 安装依赖
bash
pip install pandas openpyxl
3. （可选）生成模拟日志
bash
python generate_logs_with_date.py
会在 logs/ 文件夹下创建今天日期的三个工站日志：

SLAM_20260213.log

DISPLAY_20260213.log

PSensor_20260213.log

4. 运行分析脚本
▶️ 生成错误次数日报
bash
python count_error.py
输出示例：标定日报_20260213.csv

文件名	工站	错误次数
SLAM_20260213.log	SLAM	8
DISPLAY_20260213.log	DISPLAY	11
PSensor_20260213.log	PSensor	10
▶️ 生成错误详情报表
bash
python error_details.py
输出示例：错误详情_20260213.xlsx

文件名	时间	传感器	错误描述
SLAM_20260213.log	2026-02-13 08:15:25	Camera	图像采集超时 - 摄像头ID:cam_front
DISPLAY_20260213.log	2026-02-13 09:23:18	IMU	IMU零偏超限 - 加速度计X轴: 68mg
...	...	...	...
🔧 核心实现详解
🔹 正则提取时间与错误描述
python
pattern = r'\[(.*?)\]\s+\[ERROR\]\s+(.*)$'
\[(.*?)\]：非贪婪匹配第一个方括号 → 时间戳

\s+\[ERROR\]\s+：定位错误标记

(.*)$：匹配行尾剩余字符 → 错误描述

🔹 编码自适应
python
try:
    with open(file, 'r', encoding='utf-8') as f: ...
except UnicodeDecodeError:
    with open(file, 'r', encoding='gbk') as f: ...
写入 CSV 时使用 utf-8-sig，Excel 打开无乱码。

🔹 工站名智能提取
新格式（推荐）：工站_日期.log → split('_')[0]

旧格式：特征_工站_日期.log → 去掉后缀 → 去掉最后一段 → 查映射表

python
STATION_MAP = {
    'cam_slam': 'SLAM',
    'imu_display': 'DISPLAY',
    'psensor_eyetracking': 'PSensor/EYE',
}
🔹 传感器类型识别
基于关键词映射表，扫描整行日志，匹配即归类：

python
SENSOR_KEYWORDS = {
    '摄像头': 'Camera', 'cam': 'Camera',
    'IMU': 'IMU', '陀螺仪': 'IMU',
    'PSensor': 'PSensor', '近接': 'PSensor',
    'EYE': 'Eye Tracking', '瞳孔': 'Eye Tracking',
    ...
}
📊 产线应用价值
场景	传统方式	本工具
每日错误统计	手动打开几十个日志，搜索 [ERROR] 并计数 → 30分钟	双击脚本 → 2秒
定位高频故障传感器	逐条阅读错误描述，凭经验判断 → 易遗漏	Excel 按“传感器”列筛选 → 1秒
排查特定工站问题	依赖工程师个人记忆 → 交接困难	日报固定字段，历史可追溯
编码/命名兼容	遇到 GBK 文件或命名不规范 → 报错或读不出	自动容错 + 智能识别 → 零人工干预
📈 扩展可能性
趋势可视化：集成 matplotlib，按日期绘制各工站错误次数折线图

命令行参数：使用 argparse 支持 --date、--mode 等自定义运行方式

实时监控：结合 watchdog 监控日志文件夹，新日志到达自动分析

报警通知：当错误率超过阈值时，自动发送企业微信/钉钉消息

🧑‍💻 关于作者
本工具由XX为“产线标定算法实习”岗位面试而开发，体现以下能力：

Python 工程能力：文件批处理、正则、pandas、异常处理

传感器知识：摄像头、IMU、PSensor、Display、Eye Tracking 等标定常识

工程思维：兼容性设计、可扩展映射表、日志友好输出

问题拆解：从产线真实痛点出发，构建小而美的自动化解决方案

求职方向：产线标定 / 传感器测试 / 算法落地支持实习岗位
联系方式：your-email@example.com | GitHub

📄 许可证
MIT License

如果这份工具对你有帮助，请点亮 ⭐ 支持一下！
欢迎提 Issue 或 Pull Request 一起完善。
