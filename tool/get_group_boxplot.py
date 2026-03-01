import matplotlib.pyplot as plt
import numpy as np

# 生成示例数据
# np.random.seed(0)
# data_group_1 = [np.random.normal(loc, 0.1, 100) for loc in [0.4, 0.5, 0.6, 0.7, 0.8, 0.9]]
# data_group_2 = [np.random.normal(loc, 0.1, 100) for loc in [0.4, 0.5, 0.6, 0.7, 0.8, 0.9]]
# x_labels = [0.4, 0.5, 0.6, 0.7, 0.8, 0.9] # 定义x轴标签

def get_group_boxplot(data_group_1,data_group_2,x_labels,t,legend1,legend2):
    '''

    :param data_group_1: list
    :param data_group_2:
    :param x_labels:
    :param t: plot title
    :return:
    '''



    # 创建一个图形和轴
    plt.figure(figsize=(10, 6))

    # 绘制箱线图
    box_positions = np.arange(len(x_labels)) * 2  # 每个箱线图在x轴的位置
    plt.boxplot(data_group_1, positions=box_positions - 0.3, widths=0.5, patch_artist=True,
                boxprops=dict(facecolor='red'), medianprops=dict(color='grey'))
    plt.boxplot(data_group_2, positions=box_positions + 0.3, widths=0.5, patch_artist=True,
                boxprops=dict(facecolor='blue'), medianprops=dict(color='grey'))

    # 设置x轴刻度
    plt.xticks(box_positions, x_labels)
    plt.ylim(0,4)
    # 添加标题和标签
    plt.title(t)
    plt.xlabel('X-axis')
    plt.ylabel('Values')

    # 添加图例
    plt.legend([plt.Line2D([0], [0], color='red', lw=4),
                plt.Line2D([0], [0], color='blue', lw=4)],
               [legend1, legend2])

    # 显示图表
    return





# # 定义x轴标签
# x_labels = [0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
#
# # 创建一个图形和轴
# plt.figure(figsize=(10, 6))
#
# # 绘制箱线图
# box_positions = np.arange(len(x_labels)) * 2  # 每个箱线图在x轴的位置
# plt.boxplot(data_group_1, positions=box_positions - 0.3, widths=0.5, patch_artist=True,
#             boxprops=dict(facecolor='lightblue'), medianprops=dict(color='blue'))
# plt.boxplot(data_group_2, positions=box_positions + 0.3, widths=0.5, patch_artist=True,
#             boxprops=dict(facecolor='lightgreen'), medianprops=dict(color='green'))
#
# # 设置x轴刻度
# plt.xticks(box_positions, x_labels)
#
# # 添加标题和标签
# plt.title('Box Plots for Two Conditions at Different X-Positions')
# plt.xlabel('X-axis')
# plt.ylabel('Values')
#
# # 添加图例
# plt.legend([plt.Line2D([0], [0], color='lightblue', lw=4),
#             plt.Line2D([0], [0], color='lightgreen', lw=4)],
#            ['Condition 1', 'Condition 2'])
#
# # 显示图表
# plt.show()
