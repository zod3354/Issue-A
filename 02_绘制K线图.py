import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams
import matplotlib
matplotlib.use('TkAgg')
# 解决中文乱码
rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
rcParams['axes.unicode_minus'] = False

# 数据类型定义
dtype = [
    ("date", "U10"),
    ("weekday", "U1"),
    ("open", "f8"),
    ("high", "f8"),
    ("low", "f8"),
    ("close", "f8"),
    ("change_pct", "f8"),
    ("amplitude_pct", "f8"),
    ("volume", "i8"),
    ("amount", "f8"),
    ("turnover_pct", "f8")
]

# 百分比转换
def convert_pct_str(s):
    return float(s.strip('%'))

converters = {6: convert_pct_str, 7: convert_pct_str, 10: convert_pct_str}

# 加载数据
data = np.loadtxt(
    fname='上证etf.txt',
    skiprows=1,
    dtype=dtype,
    delimiter=None,
    converters=converters,
    encoding='utf-8',
    ndmin=1
)

# 取数据
x = np.arange(len(data))
dates = data['date']
open_p = data['open']
high_p = data['high']
low_p = data['low']
close_p = data['close']
volume = data['volume']

# ------------------ 专业双面板：上K线 + 下成交量 ------------------
fig = plt.figure(figsize=(14, 9), facecolor='#f8f8f8')

# 上图：K线（占70%高度）
ax1 = plt.subplot2grid((7, 1), (0, 0), rowspan=5)
# 下图：成交量（占30%高度）
ax2 = plt.subplot2grid((7, 1), (5, 0), rowspan=2, sharex=ax1)

# ------------------ 画 K 线 ------------------
for i in x:
    # 影线：最高价到最低价
    ax1.plot([i, i], [low_p[i], high_p[i]], color='black', linewidth=1)

    # 实体：开盘到收盘
    if close_p[i] >= open_p[i]:
        ax1.plot([i, i], [open_p[i], close_p[i]], color='red', linewidth=6)
    else:
        ax1.plot([i, i], [open_p[i], close_p[i]], color='green', linewidth=6)

ax1.set_title('上证ETF K线 & 成交量', fontsize=18, pad=20)
ax1.set_ylabel('价格', fontsize=14)
ax1.grid(True, linestyle='--', alpha=0.6)

# ------------------ 画 成交量 ------------------
for i in x:
    if close_p[i] >= open_p[i]:
        ax2.bar(i, volume[i], color='red', width=0.8)
    else:
        ax2.bar(i, volume[i], color='green', width=0.8)

ax2.set_ylabel('成交量', fontsize=14)
ax2.grid(True, linestyle='--', alpha=0.6)

# X轴日期只在下边显示
step = 10
plt.xticks(x[::step], dates[::step], rotation=45, ha='right')

plt.tight_layout()
plt.show()