
import PyWGCNA
import pandas as pd
import networkx as nx
import numpy as np
from get_CorrNet import get_CorrNet
from get_CommonNet import get_CommonNet
from NetShow import NetShow
from get_NESH import get_NESH
from get_Betweenness import get_Betweenness
from organ_FisherTest import organ_FT
from heatmap_threshow import get_heatmeap_threshown

s = ['heart','liver','spleen','lung','kidney']
h = ['acute-HFD_Ctrl','acute-HFD_Half','acute-HFD_Two']
n = ['acute-ND_Ctrl','acute-ND_Half','acute-ND_Two']


def get_Netindex(G):

    total_nodes = G.number_of_nodes()

    total_edges = G.number_of_edges()

    # 网络密度
    density = nx.density(G)

    # 平均聚类系数
    average_clustering_coefficient = nx.average_clustering(G)

    # 平均路径长度
    largest = max(nx.connected_components(G), key=len)
    largest_connected_subgraph = G.subgraph(largest)
    average_path_length = nx.average_shortest_path_length(largest_connected_subgraph)


    return total_nodes,total_edges,density,average_clustering_coefficient,average_path_length


dataload = 'E:/OrganNet/Results/20240530_WGCNA_acute/'
WGCNA_Netload = 'E:/OrganNet/Results/20240530_WGCNA_acute/corrNet_WGCNA/'
resload = 'E:/OrganNet/Results/20240530_WGCNA_acute/NESH_DeltaB/'

'''
# 1.基于WGCNA生成邻接矩阵,不需要特定阈值

for i in range(len(h)):

    print(str(h[i]))

    pyWGCNA_5xFAD = PyWGCNA.WGCNA(
                                  geneExpPath=dataload + str(h[i]) + '.csv',
                                  outputPath='E:/OrganNet/Results/20240530_WGCNA_acute/',
                                  save=True)

    # return self.adjacency
    df = pyWGCNA_5xFAD.findModules()

    df.to_excel(WGCNA_Netload + str(h[i]) + '.xlsx')

'''
'''
# 2.网络指标

c = ['red','blue','green','orange','darkviolet']
# 棕色，深蓝，淡绿，红，黄
i = 0
for ii in [1,2]:
    print(str(h[i]),str(h[ii]))

    df1 = pd.read_excel(WGCNA_Netload + str(h[i]) + '.xlsx',index_col=0)
    df2 = pd.read_excel(WGCNA_Netload + str(h[ii]) + '.xlsx',index_col=0)

    ControlNet = df1.values
    CaseNet = df2.values

    ControlKEGG = df1.index
    CaseKEGG = df2.index

    print('done-1')

    nodes = CaseKEGG
    nodecolorlist = []
    for q in nodes:
        qq = q.split('_')[0]
        nodecolorlist.append(c[s.index(qq)])

    n_nodes = len(nodes)
    radius = 100  # 可以根据需要调整半径大小
    theta = np.random.uniform(0, 2 * np.pi, n_nodes)
    r = radius * np.sqrt(np.random.uniform(0, 2, n_nodes))
    pos = {node: (r[i] * np.cos(theta[i]), r[i] * np.sin(theta[i])) for i, node in enumerate(nodes)}


    filtered_ControlNet, filtered_CaseNet = get_CommonNet(ControlNet, CaseNet, ControlKEGG, CaseKEGG)
    print('done-2')

    # 3. 计算NESH 和 DeltaB

    NESHlist = get_NESH(filtered_ControlNet, filtered_CaseNet)
    print('#3')

    DeltaBlist = get_Betweenness(filtered_ControlNet, filtered_CaseNet)
    print('#4')

    Npd = pd.DataFrame()
    Npd['NESH'] = NESHlist
    Npd['DeltaB'] = DeltaBlist
    Npd.index = list(filtered_CaseNet.nodes())
    Npd.to_excel(resload + str(h[i]) + '_' + str(h[ii]) + '.xlsx')

'''


    # # 2.计算网络指标
    # figsave = 'E:/OrganNet/Results/20240530_WGCNA_acute/corrNet_WGCNA/Fig/'
    #
    # NetShow(filtered_ControlNet, nodecolorlist, pos, str(h[i]) + '_' + str(h[ii]),
    #         figsave + str(h[i]) + '_' + str(h[ii]) + '_Control' + '.jpg')
    # NetShow(filtered_CaseNet, nodecolorlist, pos, str(h[i]) + '_' + str(h[ii]),
    #         figsave + str(h[i]) + '_' + str(h[ii]) + '_Case' + '.jpg')
    #
    # a1, b1, c1, d1, e1 = get_Netindex(filtered_ControlNet)
    # a2, b2, c2, d2, e2 = get_Netindex(filtered_CaseNet)
    #
    # gdf1 = pd.DataFrame([a1, b1, c1, d1, e1])
    # gdf1.to_excel(WGCNA_Netload + 'Netindex_' + str(h[i]) + '_' + str(h[ii]) + '_Control'+'.xlsx')
    #
    # gdf2 = pd.DataFrame([a2, b2, c2, d2, e2])
    # gdf2.to_excel(WGCNA_Netload + 'Netindex_' + str(h[i]) + '_' + str(h[ii]) + '_Case'+'.xlsx')
    #
    # print('control', a1, b1, c1, d1, e1)
    # print('case', a2, b2, c2, d2, e2)


# 4.参数网格化搜索
#要改输出地址 H0_H1 或者 N0_N1

neshrth = [round(x, 1) for x in range(10, 25)]
neshrth = [x / 10 for x in neshrth]

deltabrth =  [round(x, 1) for x in range(0, 3)]
deltabrth = [x / 10 for x in deltabrth]


i = 0
for ii in [1,2]:


    colorlist = ['#0077BE','#FFD700','#00A86B']

    saveload = 'E:/OrganNet/Results/20240530_WGCNA_acute/网格搜索化Fig/H0_H'+str(ii) + '/'  # 改1/1  H 或者 N

    resload = 'E:/OrganNet/Results/20240530_WGCNA_acute/NESH_DeltaB/'


    for sid in range(len(s)):

        ss = s[sid]
        colormatrix = np.zeros((len(neshrth), len(deltabrth)))
        for ne in neshrth:
            for de in deltabrth:

                Apd = pd.read_excel(resload + str(h[i]) + '_' + str(h[ii]) + '.xlsx',index_col = 0)
                result = Apd[(Apd['NESH'] >= ne) & (Apd['DeltaB'] > de)]

                print(len(Apd),len(result))
                organ_pval = organ_FT(Apd,s,result)
        #
                y = list(organ_pval.iloc[:,0])
                colormatrix[neshrth.index(ne),deltabrth.index(de)] = y[sid]

        df = pd.DataFrame(colormatrix)
        df.index = neshrth
        df.columns = deltabrth
        title = ss
        get_heatmeap_threshown(df,0.05,0.1,title,saveload + title + '.png')








