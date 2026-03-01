
import numpy as np


def get_z_score(refData, sample):
    Z = []
    print('len(sample)',len(sample))
    for i in range(len(sample)):
        a = sample[i]

        mean = np.sum(refData[i, :]) / refData.shape[1]

        std = np.std(refData[i, :])

        zscore = abs(a - mean) / std

        Z.append(zscore)
    zall = np.sum(Z)


    return Z