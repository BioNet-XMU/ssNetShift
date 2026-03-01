

import pandas as pd
import numpy as np
from get_ssNetShift import get_single_NetShfit


# 1.please input ... and set parameters

resload = 'D:/ssNetShift/Dataset/'
APpd = pd.read_excel(resload + 'P.xlsx',index_col=0)
print(APpd)
ANpd = pd.read_excel(resload + 'N.xlsx',index_col=0)
athr = 1.65  # Z-score threshold for edge selection
zthr = 1.65  # Driver identification threshold

P_mean_edge = 514 # the mean edge count of all samples in corresponding group after initial threshold
N_mean_edge = 64
m = 0.016        #The mean and standard deviation of all samples, used for normalization
s = 2.442

# Example
# 2.for sample in disease group
N_corrpd = ANpd.corr()
N = len(ANpd)
RNpd = pd.DataFrame()
for r in list(APpd.index):
    print('proceeding to the sample-- :',list(APpd.index).index(r))
    new_row = APpd.loc[[r]]
    ANpd_new = pd.concat([new_row, ANpd], ignore_index=True)
    Net_a_pd = ANpd_new.corr()
    Net_a_q_pd = ANpd.corr()

    Net_q_pd = (N+1) * (Net_a_pd - Net_a_q_pd) + Net_a_q_pd
    np.fill_diagonal(Net_q_pd.values, 0)

    Net_q_pd_transformed = (Net_q_pd - m)/s

    N_corr = N_corrpd.values
    N_corr = np.triu(N_corr)
    new_N_corrpd = pd.DataFrame(N_corr)
    new_N_corrpd.index = list(N_corrpd.index)
    new_N_corrpd.columns = list(N_corrpd.columns)

    NESHlist_weight_i, Deltalist_i, ai, bi = get_single_NetShfit(new_N_corrpd,Net_q_pd_transformed,athr,P_mean_edge )

    RNpd[r + '  NESH'] =  NESHlist_weight_i
    RNpd[r + '  DeltaB'] = Deltalist_i
    RNpd[r + '  NESH_metalist'] = ai
    RNpd[r + '  Delta_metalist'] = bi

RNpd.to_excel(resload + 'single sample driving results_P.xlsx' )

r_p = r

# 3.for sample in healthy group
N_corrpd = ANpd.corr()  # 计算健康组样本的相关性系数  基准
N = len(ANpd)

for r in list(ANpd.index):
    print('proceeding to the sample-- :',list(ANpd.index).index(r))
    Net_a_pd = ANpd.corr()
    df = ANpd.drop(r, axis=0)  # 保持原ANpd不变

    Net_a_q_pd = df.corr()

    Net_q_pd = N * (Net_a_pd - Net_a_q_pd) + Net_a_q_pd
    np.fill_diagonal(Net_q_pd.values, 0)
    np.fill_diagonal(N_corrpd.values,0)


    Net_q_pd_transformed = (Net_q_pd - m) / s

    N_corr = N_corrpd.values
    N_corr = np.triu(N_corr)
    new_N_corrpd = pd.DataFrame(N_corr)
    new_N_corrpd.index = list(N_corrpd.index)
    new_N_corrpd.columns = list(N_corrpd.columns)

    NESHlist_weight_i, Deltalist_i, ai, bi = get_single_NetShfit(new_N_corrpd, Net_q_pd_transformed,athr,64)
#
    RNpd[r + '  NESH'] =  NESHlist_weight_i
    RNpd[r + '  DeltaB'] = Deltalist_i
    RNpd[r + '  NESH_metalist'] = ai
    RNpd[r + '  Delta_metalist'] = bi
RNpd.to_excel(resload + 'single sample driving results_N.xlsx'  )

r_n = r

# 4.Calculate the NESH matrix and DeltaB matrix.
Respd_N = pd.read_excel(resload + 'single sample driving results_N.xlsx',index_col=0,keep_default_na=False)
Respd_P = pd.read_excel(resload + 'single sample driving results_P.xlsx',index_col=0,keep_default_na=False)
Respd_N = Respd_N.sort_values(by=r_n + '  Delta_metalist', ascending=True).reset_index(drop=True)
Respd_P = Respd_P.sort_values(by=r_p + '  Delta_metalist', ascending=True).reset_index(drop=True)


Respd_P.replace('null', np.nan, inplace=True)
Respd_N.replace('null', np.nan, inplace=True)

NESH_N = np.zeros((len(list(ANpd.columns)),len(list(ANpd.index))))
NESH_P = np.zeros((len(list(APpd.columns)),len(list(APpd.index))))

DeltaB_N = np.zeros((len(list(ANpd.columns)),len(list(ANpd.index))))
DeltaB_P = np.zeros((len(list(APpd.columns)),len(list(APpd.index))))

samples_N = list(ANpd.index)
samples_P = list(APpd.index)


for i in range(len(samples_N)):
    nesh_n = list(Respd_N[samples_N[i] + '  NESH'])
    deltab_n = list(Respd_N[samples_N[i] + '  DeltaB'])
    NESH_N[:,i] = nesh_n
    DeltaB_N[:,i]= deltab_n


for i in range(len(samples_P)):
    nesh_p = list(Respd_P[samples_P[i] + '  NESH'])
    deltab_p = list(Respd_P[samples_P[i] + '  DeltaB'])
    NESH_P[:,i] = nesh_p
    DeltaB_P[:,i] = deltab_p

df_nesh_n = pd.DataFrame(NESH_N)
df_nesh_n.index = list(Respd_N[r_n + '  Delta_metalist'])
df_nesh_n.columns = list(ANpd.index)
df_nesh_n.to_excel(resload + 'NESH_N.xlsx')

df_nesh_p = pd.DataFrame(NESH_P)
df_nesh_p.index = list(Respd_P[r_p + '  Delta_metalist'])
df_nesh_p.columns = list(APpd.index)
df_nesh_p.to_excel(resload + 'NESH_P.xlsx')

df_deltab_p = pd.DataFrame(DeltaB_P)
df_deltab_p.index = list(Respd_P[r_p + '  Delta_metalist'])
df_deltab_p.columns = list(APpd.index)
df_deltab_p.to_excel(resload + 'DeltaB_P.xlsx')

# 5.Diver Metabolite Identification

Npd = pd.read_excel(resload + 'NESH_N.xlsx',index_col=0,keep_default_na=False)
Ppd = pd.read_excel(resload + 'NESH_P.xlsx',index_col=0,keep_default_na=False)
N = Npd.values
P = Ppd.values

P_nesh_zscore = np.zeros((P.shape[0],P.shape[1]))

for i in range(P.shape[0]):

    nesh_p = P[i,:]
    nesh_n = N[i,:]

    nesh_n = [x for x in nesh_n if x != '']

    nesh_p_z = [abs(k - np.mean(nesh_n))/np.std(nesh_n) if k != '' else 0 for k in nesh_p]


    P_nesh_zscore[i,:] = nesh_p_z

NPZpd = pd.DataFrame(P_nesh_zscore)
NPZpd.index = list(Ppd.index)
NPZpd.columns = list(Ppd.columns)
NPZpd.to_excel(resload + 'NESH_zscore_P.xlsx')


NPZpd = pd.read_excel(resload + 'NESH_zscore_P.xlsx',index_col=0)
DPZpd = pd.read_excel(resload + 'DeltaB_P.xlsx',index_col=0)

NESH = NPZpd.values
DeltaB = DPZpd.values


BiNESH = NESH
BiNESH = np.where((BiNESH > zthr) & (DeltaB > 0), 1, 0)  # 样本0-1化

df = pd.DataFrame(BiNESH)
df.index = list(NPZpd.index)
df.columns = list(NPZpd.columns)

df.to_excel(resload + 'Driver_metabolites.xlsx')