import random
import datetime
import os

# 确保 logs 文件夹存在
os.makedirs('logs', exist_ok=True)

# 获取今天的日期字符串
today = datetime.datetime.now().strftime('%Y%m%d')  # 例如 '20260213'

# 定义不同工站的日志模板
stations = {
    'SLAM': [
        "[{time}] [INFO] 摄像头内参采集",
        "[{time}] [ERROR] 图像采集超时 - 摄像头ID:cam_front",
        "[{time}] [ERROR] 重投影误差超标",
        "[{time}] [INFO] SLAM标定完成",
    ],
    'DISPLAY': [
        "[{time}] [INFO] 屏幕均匀性标定",
        "[{time}] [ERROR] IMU零偏超限",
        "[{time}] [ERROR] 陀螺仪温补失败",
        "[{time}] [INFO] 地磁计标定完成",
    ],
    'PSensor': [
        "[{time}] [INFO] 近接传感器标定",
        "[{time}] [ERROR] 距离推算偏差",
        "[{time}] [WARNING] 环境光干扰",
        "[{time}] [ERROR] 瞳孔识别失败",
    ],
}

# 每个工站生成一个日志文件
for station, templates in stations.items():
    filename = f"logs/{station}_{today}.log"   # 例如 logs/SLAM_20260213.log
    with open(filename, 'w', encoding='utf-8') as f:
        # 随机生成 15~25 行日志
        for _ in range(random.randint(15, 25)):
            # 随机选择一个模板
            template = random.choice(templates)
            # 生成随机时间（今天的 8:00~18:00）
            hour = random.randint(8, 17)
            minute = random.randint(0, 59)
            second = random.randint(0, 59)
            time_str = f"{today[:4]}-{today[4:6]}-{today[6:]} {hour:02d}:{minute:02d}:{second:02d}"
            line = template.format(time=time_str)
            f.write(line + "\n")
    print(f"生成: {filename}")

print("✅ 带日期的模拟日志文件生成完毕！")