

import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd



# 示例数据
np.random.seed(0)
data1 = np.random.normal(100, 10, 200)
data2 = np.random.normal(90, 20, 200)

def get_boxplot(data1,data2):

    '''

    :param data1:
    :param data2:
    :return:
    '''

    # 设置Seaborn样式
    sns.set(style="whitegrid", palette="pastel")

    # 创建一个DataFrame
    df = pd.DataFrame({
        'Values': np.concatenate([data1, data2]),
        'Group': ['Group 1'] * 200 + ['Group 2'] * 200
    })

    # 绘制箱线图
    plt.figure(figsize=(10, 6))  # 设置图表大小
    sns.boxplot(x='Group', y='Values', data=df, width=0.6, linewidth=2.5, saturation=0.75,color = 'forestgreen')

    # 添加数据点
    sns.stripplot(x='Group', y='Values', data=df, jitter=True, size=6, color="blue", alpha=0.5)

    # 添加标题和标签
    plt.title('Enhanced Box Plot of Two Groups', fontsize=16)
    plt.xlabel('Group', fontsize=14)
    plt.ylabel('Values', fontsize=14)

    # 美化图表
    plt.grid(True, linestyle='--', alpha=0.6)  # 添加网格线
    plt.xticks(fontsize=12)
    plt.yticks(fontsize=12)

    # 显示图表
    plt.show()


    return




