import glob
import csv
from datetime import datetime

# 文件名关键词 → 工站名 映射（保留，用于旧格式）
STATION_MAP = {
    'cam_slam': 'SLAM',
    'imu_display': 'DISPLAY',
    'psensor_eyetracking': 'PSensor/EYE',
    # 新格式也能直接映射
    'SLAM': 'SLAM',
    'DISPLAY': 'DISPLAY',
    'PSensor': 'PSensor',
    'EYE': 'Eye Tracking',
}

today_str = datetime.now().strftime('%Y%m%d')
log_files = glob.glob(f'logs/*_{today_str}.log')  # 只处理今天日志

results = []

for file in log_files:
    error_count = 0
    try:
        with open(file, 'r', encoding='utf-8') as f:
            for line in f:
                if '[ERROR]' in line:
                    error_count += 1
    except UnicodeDecodeError:
        with open(file, 'r', encoding='gbk') as f:
            for line in f:
                if '[ERROR]' in line:
                    error_count += 1

    filename = file.split('\\')[-1].split('/')[-1]  # 纯文件名
    base_name = filename.replace('.log', '')        # 去掉 .log
    parts = base_name.split('_')

    # ---------- 智能提取工站名 ----------
    if parts[0] in ['SLAM', 'DISPLAY', 'PSensor', 'EYE']:
        # 新格式：工站名_日期
        station = parts[0]
    else:
        # 旧格式：cam_slam_日期 → 取 cam_slam 查表
        key = '_'.join(parts[:-1])  # 去掉最后一个日期部分
        station = STATION_MAP.get(key, '未知')
    # ---------------------------------

    results.append([filename, station, error_count])

# 输出日报
csv_filename = f'标定日报_{today_str}.csv'
with open(csv_filename, 'w', newline='', encoding='utf-8-sig') as f:
    writer = csv.writer(f)
    writer.writerow(['文件名', '工站', '错误次数'])
    writer.writerows(results)

print(f'✅ 统计完成，已保存为 {csv_filename}')