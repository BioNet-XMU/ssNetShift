
import numpy as np
import pandas as pd

def get_CorrNet(matrix,thr ):

    '''

    :param matrix:
    :param thr:
    :return: 保留相关系数
    '''

    result = np.where(abs(matrix) > thr, matrix, 0)

    # result[result != 0] = 1
    np.fill_diagonal(result, 0)

    return result

# 通过测试
# M2 = np.array([[0,3,0,8,9],[3,0,0,4,10],[0,0,0,7,0],[8,4,7,0,0],[9,10,0,0,0]])
# a = get_CorrNet(M2,8)
# print(a)