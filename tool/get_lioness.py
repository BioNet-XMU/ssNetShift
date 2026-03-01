


import numpy as np
import pandas as pd


def get_lioness(ANpd):
    '''

    :param ANpd: 行是样本，列是代谢物
    :return: lioness network df格式
    '''
    N = len(ANpd)
    Net_q_list = []

    for r in list(ANpd.index):
        Net_a = ANpd.corr()
        df = ANpd.drop(r, axis=0)
        Net_a_q = df.corr()

        Net_q = N * (Net_a - Net_a_q) + Net_a_q
        Net_q_list.append(Net_q)

    return Net_q_list