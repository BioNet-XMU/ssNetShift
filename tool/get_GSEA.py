import numpy as np


def gsea(expression_data, gene_sets, phenotype_labels):
    # 基因表达数据：expression_data[i][j]表示第i个样本的第j个基因的表达量
    # 基因集合：gene_sets是一个字典，key是基因集合名称，value是基因集合的基因列表
    # 表型标签：phenotype_labels[i]表示第i个样本的表型标签，例如对照组和实验组的标签

    # 根据表型标签将基因表达数据分组
    groups = {}
    for i, label in enumerate(phenotype_labels):
        if label not in groups:
            groups[label] = []
        groups[label].append(i)
    print('group:',groups)
    # 计算基因表达数据的排名
    ranked_expression_data = np.argsort(expression_data, axis=1)
    print('ranked_expression_data',ranked_expression_data.shape)
    # 初始化富集分析结果
    enrichment_results = {}

    # 遍历每个基因集合
    for gene_set_name, gene_set in gene_sets.items():
        # 计算每个基因集合在每个样本中的基因集得分
        gene_set_scores = []
        for i in range(len(expression_data)):
            # 计算基因集合中的基因在当前样本中的排名得分之和
            gene_set_score = 0
            for gene in gene_set:
                # 检查基因是否在基因表达数据中出现
                if gene in ranked_expression_data[i]:
                    gene_idx = np.where(ranked_expression_data[i] == gene)[0][0]
                    gene_set_score += gene_idx + 1
            gene_set_scores.append(gene_set_score)

        # 计算基因集合在每个基因表达数据分组中的富集分数
        enrichment_scores = {}
        for group_label, group_samples in groups.items():
            group_gene_set_scores = [gene_set_scores[sample_idx] for sample_idx in group_samples]
            enrichment_score = np.mean(group_gene_set_scores)
            enrichment_scores[group_label] = enrichment_score

        enrichment_results[gene_set_name] = enrichment_scores

    return enrichment_results


# 示例数据
expression_data = np.random.rand(20, 100)
print('expression_data',expression_data.shape)
gene_sets = {
    'Pathway1': ['Gene1', 'Gene2', 'Gene3'],
    'Pathway2': ['Gene4', 'Gene5', 'Gene6']
}
phenotype_labels = ['Control'] * 10 + ['Treatment'] * 10
print('phenotype_labels',phenotype_labels)
# 运行GSEA分析
results = gsea(expression_data, gene_sets, phenotype_labels)
print(results)