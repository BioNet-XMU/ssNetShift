
'''

离群样本剔除

'''


from matplotlib.patches import Ellipse


def plot_point_cov(points, nstd=3, ax=None, **kwargs):
    # 求所有点的均值作为置信圆的圆心
    pos = points.mean(axis=0)
    # 求协方差
    cov = np.cov(points, rowvar=False)

    return plot_cov_ellipse(cov, pos, nstd, ax, **kwargs)


def plot_cov_ellipse(cov, pos, nstd=3, ax=None, **kwargs):
    def eigsorted(cov):
        cov = np.array(cov)
        vals, vecs = np.linalg.eigh(cov)
        order = vals.argsort()[::-1]
        return vals[order], vecs[:, order]

    if ax is None:
        ax = plt.gca()
    vals, vecs = eigsorted(cov)

    theta = np.degrees(np.arctan2(*vecs[:, 0][::-1]))
    width, height = 2 * nstd * np.sqrt(vals)
    ellip = Ellipse(xy=pos, width=width, height=height, angle=theta, **kwargs)
    ax.add_artist(ellip)
    return ellip


'''画置信圆'''


def show_ellipse(X_pca, y, pca, flag=1):
    # 定义颜色

    colors = ['tab:blue', 'tab:orange', 'seagreen']
    # regions = ['Ethiopia', 'Somalia', 'Kenya']
    # regions = ['HFD_C', 'HFD_half', 'HFD_two']
    regions = ['ND_C', 'ND_half', 'ND_two']

    # 定义分辨率
    # plt.figure(dpi=300, figsize=(50, 50))
    # 三分类则为3
    for i in range(0, 3):
        pts = X_pca[y == int(i), :]
        new_x, new_y = X_pca[y == i, 0], X_pca[y == i, 1]

        plt.plot(new_x, new_y, '.', color=colors[i], label=regions[i], markersize=14)

        plot_point_cov(pts, nstd=3, alpha=0.25, color=colors[i])

    # 添加坐标轴
    plt.xlim(-20, 20)
    plt.ylim(-20, 20)
    plt.xticks(size=16, family='Times New Roman')
    plt.yticks(size=16, family='Times New Roman')
    font = {'family': 'Times New Roman', 'size': 16}
    plt.xlabel('PC1 ({} %)'.format(round(pca.explained_variance_ratio_[0] * 100, 2)), font)
    plt.ylabel('PC2 ({} %)'.format(round(pca.explained_variance_ratio_[1] * 100, 2)), font)

    plt.legend(prop={"family": "Times New Roman", "size": 9}, loc='upper right')
    plt.show()


import pandas as pd
from sklearn.decomposition import PCA
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris


HFD = ['HFDCtrl','HFD0.5ppm','HFD2ppm']
ND = ['ND-Ctrl','ND-0.5ppm','ND-2ppm']


for ss in ['spleen']:

    print(ss)
    Apd = pd.read_excel('F:\OrganNet\Dataset/1-多脏器代谢组学-原始数据.xlsx',sheet_name=ss)


    KEGGID = list(Apd['Name'])


    nHFD_C = [i for i in Apd.columns if i[0:len(HFD[0])] == HFD[0]]
    nHFD_half = [i for i in Apd.columns if i[0:len(HFD[1])] == HFD[1]]
    nHFD_two = [i for i in Apd.columns if i[0:len(HFD[2])] == HFD[2]]

    nND_C = [i for i in Apd.columns if i[0:len(ND[0])] == ND[0]]
    nND_half = [i for i in Apd.columns if i[0:len(ND[1])] == ND[1]]
    nND_two = [i for i in Apd.columns if i[0:len(ND[2])] == ND[2]]

    # HFD_C = np.log10(Apd[nHFD_C].values)
    # HFD_half = np.log10(Apd[nHFD_half].values)
    # HFD_two = np.log10(Apd[nHFD_two].values)
    #
    #
    # ND_C = np.log10(Apd[nND_C].values)
    # ND_half = np.log10(Apd[nND_half].values)
    # ND_two = np.log10(Apd[nND_two].values)
    #
    # P = np.hstack((HFD_C,HFD_half))
    # P = np.hstack((P,HFD_two))
    # X = P.T
    # print(X.shape)


    # allgroup1 = nHFD_C + nHFD_half + nHFD_two
    allgroup1 = nND_C + nND_half + nND_two

    allmatrix = np.log10(Apd[allgroup1].values)

    print(allmatrix.shape)

    X = allmatrix
    X = X.T




    # # auto scaling
    F = np.zeros((X.shape[0],X.shape[1]))
    for xx in range(X.shape[0]):
        for xxx in range(X.shape[1]):
            F[xx,xxx] = (X[xx,xxx]-np.mean(X[:,xxx]))/np.std(X[:,xxx])

    print(F.shape)
    #
    # y = [0 for x in range(len(nHFD_C))] + [1 for xx in range(len(nHFD_half)) ] +[2 for xxx in range(len(nHFD_two)) ]
    y = [0 for x in range(len(nND_C))] + [1 for xx in range(len(nND_half)) ] +[2 for xxx in range(len(nND_two)) ]



    # y = [0 for x in range(HFD_C.shape[1])] + [1 for xx in range(HFD_half.shape[1]) ] +[2 for xxx in range(HFD_two.shape[1]) ]
    y = np.array(y,dtype=np.int8)
    print(y)



    labels1 = ['HFD_C', 'HFD_half', 'HFD_two']
    labels2 = ['ND_C','ND_half','ND_two']


    print(y.shape)
    print(type(y[0]))
    n_components = 2
    pca = PCA(n_components=n_components)
    print(pca)
    X_pca = pca.fit_transform(X)
    print(X_pca)
    show_ellipse(X_pca, y, pca)