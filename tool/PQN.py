import numpy as np
import pandas as pd



# 关于器官的   在20231205.py

# 1.PQN function

def get_PQN(M):

    # step-1
    medianlist = []
    for i in range(M.shape[0]):
        m = np.median(M[i,:])
        medianlist.append(m)

    # step-2
    R = np.zeros((M.shape[0],M.shape[1]))
    for j in range(M.shape[1]):
        js = M[:,j]
        js_n1 = [medianlist[k]/js[k] for k in range(len(js))]

        beta = np.median(js_n1)
        js_n = [beta*js[x] for x in range(len(js))]

        R[:,j] = js_n


    return R



Kpd = pd.read_excel('F:\OrganNet\Dataset/overlap_cpd_organ.xlsx')
over_KEGG = Kpd['KEGG ID']



mpd = pd.read_excel('F:\OrganNet\Dataset/network1\largest_metabolites.xlsx')
nodes = list(mpd['metabolites'])


HFD = ['HFDCtrl','HFD0.5ppm','HFD2ppm']
ND = ['NDCtrl','ND0.5ppm','ND2ppm']
# 1.PQN normalization

s = ['lung','heart','kidney','liver','spleen']
h = ['HFD_C','HFD_half','HFD_two']
n = ['ND_C','ND_half','ND_two']

# 2. loading five organ datasets

u = 'HFD_two'

with pd.ExcelWriter('F:\OrganNet\Dataset\Serum_PQN_Log/'+u+'.xlsx') as writer:



    # Mpd = pd.read_excel('F:\OrganNet\Dataset/6-多脏器代谢组学_overlap_原始数据.xlsx',sheet_name = ss,index_col=0)
    Mpd = pd.read_excel('F:\OrganNet\Dataset/4-ozone血清代谢.xlsx',index_col=0)


    MID = list(Mpd['KEGG'])

    MID1pd = pd.DataFrame(MID)
    MID1pd.columns = ['KEGG ID']
    MID1pd.to_excel('F:\OrganNet\Dataset\Serum_PQN_Log/serum_KEGG.xlsx')


    HFD_C = [i for i in Mpd.columns if i[0:len(HFD[0])] == HFD[0]]
    HFD_half = [i for i in Mpd.columns if i[0:len(HFD[1])] == HFD[1]]
    HFD_two = [i for i in Mpd.columns if i[0:len(HFD[2])] == HFD[2]]

    ND_C = [i for i in Mpd.columns if i[0:len(ND[0])] == ND[0]]
    ND_half = [i for i in Mpd.columns if i[0:len(ND[1])] == ND[1]]
    ND_two = [i for i in Mpd.columns if i[0:len(ND[2])] == ND[2]]





    HFD_C_pd = Mpd[HFD_two]   #  改动 __________________________________
    print(HFD_C_pd)

    H = HFD_C_pd.values

    # 1. Log 10 的计算
    H_log = np.log10(H)

    H_log = get_PQN(H_log)


    H_log_pd = pd.DataFrame(H_log)
    H_log_pd.index = HFD_C_pd.index
    H_log_pd.columns = HFD_C_pd.columns
    # print(H)
    HFD_C_pd.to_excel('F:\OrganNet\Dataset\Serum_PQN_Log/'+u+'.xlsx')
    H_log_pd.to_excel(writer)
    print('ok')


