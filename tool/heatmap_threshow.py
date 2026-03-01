import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, LinearSegmentedColormap
import seaborn as sns


def get_heatmeap_threshown(matrixpd,thr1,thr2,title,saveload):

    # 定义颜色映射
    colors = [(0, 'red'), (thr1, 'orange'), (thr2, 'yellow'), (1, 'grey')]  # 定义渐变颜色
    # colors = [(0, 'red'), (thr1, 'orange'), (thr2, 'gold'), (1, 'grey')]
    # 定义渐变颜色映射
    cmap = LinearSegmentedColormap.from_list("custom", colors)

    # 创建图像
    fig = plt.figure()
    ax = plt.gca()

    # 绘制热图
    sns.heatmap(matrixpd, cmap=cmap, vmin=0, vmax=1)

    # 添加颜色条
    # plt.colorbar(heatmap, ax=ax, label='Value')

    # 添加标题
    # plt.title('Custom Heatmap')
    plt.rcParams['font.family'] = 'Times New Roman'
    plt.rcParams['font.weight'] = 'bold'
    plt.title(title,fontdict={'fontsize': 15, 'fontweight': 'bold','family': 'Times New Roman'})
    # 显示图像
    plt.ylabel("NESH score",  fontsize=14)
    plt.xlabel("DeltaB", fontsize=14)
    plt.xticks(fontsize = 10)
    plt.yticks(fontsize = 10,rotation='horizontal')

    plt.vlines([1, 2], *plt.gca().get_ylim(), colors='beige', linewidth=1,linestyle = 'dashed')
    plt.hlines([e+1 for e in range(10)], *plt.gca().get_xlim(), colors='beige', linewidth=1,linestyle = 'dashed')
    plt.savefig(saveload, format='jpg')
    plt.show()

    return