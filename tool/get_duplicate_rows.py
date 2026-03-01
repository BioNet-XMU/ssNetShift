


import numpy as np
import pandas as pd


def get_duplicate_rows(df):
    # 找到重复的行
    duplicated_rows = df[df.duplicated(keep=False)]

    # # 输出具体的重复行
    # print("具体的重复行：")
    x = []
    for _, row in duplicated_rows.iterrows():
        duplicate_rows = df[(df == row).all(axis=1)]
        x.append(list(duplicate_rows.index))
        # print(duplicate_rows)
        # print()

    y = list(set(tuple(row) for row in x))
    # print(y)

    return y