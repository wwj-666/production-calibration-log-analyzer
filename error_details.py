import glob
import re
import pandas as pd


# 传感器关键词映射
SENSOR_KEYWORDS = {
    '摄像头': 'Camera',
    'cam': 'Camera',
    '图像': 'Camera',
    '棋盘格': 'Camera',
    
    'IMU': 'IMU',
    '加速度': 'IMU',
    '陀螺仪': 'IMU',
    '地磁': 'Magnetometer',
    
    '屏幕': 'Display',
    '亮度': 'Display',
    '色度': 'Display',
    
    'PSensor': 'PSensor',
    '近接': 'PSensor',
    '距离': 'PSensor',
    
    'EYE': 'Eye Tracking',
    '瞳孔': 'Eye Tracking',
    'VST': 'VST',
    '虚实': 'VST',
}
def detect_sensor(log_line):
    """根据日志行内容判断传感器类型"""
    log_line_lower = log_line.lower()  # 统一转小写，不区分大小写
    for keyword, sensor_type in SENSOR_KEYWORDS.items():
        if keyword.lower() in log_line_lower:
            return sensor_type
    return '其他'  # 没匹配到就返回“其他”   

log_files = glob.glob('./logs/*.log')
records = []

pattern = r'\[(.*?)\]\s+\[ERROR\]\s+(.*)$'   # 匹配时间和错误描述

for file in log_files:
    with open(file, 'r', encoding='utf-8') as f:
        for line in f:
            match = re.search(pattern, line)
            if match:
                timestamp = match.group(1)  
                error_msg = match.group(2)
                filename = file.split('/')[-1]
                sensor = detect_sensor(line)
                records.append([filename, timestamp, sensor, error_msg])

df = pd.DataFrame(records, columns=['文件名', '时间',  '传感器类型','错误描述',])
df.to_excel('error_details.xlsx', index=False)
print('已生成 error_details.xlsx')