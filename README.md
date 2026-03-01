# *Single-Sample Network Shift Analysis for Driver Metabolite Identification*

ssNetShift is a Python implementation for identifying driver metabolites at the single-sample level by quantifying metabolic network rewiring relative to a reference group.

## 1. Requirements
   • Python ≥ 3.7 <br>
No GPU or parallel computing is required. <br>
The method can be executed on a standard desktop or laptop (≥ 8 GB RAM recommended). <br>

## 2. Input Data Format
The method requires two metabolite abundance matrices:<br>
### (1) Reference group matrix
• Rows: reference samples (e.g., healthy controls)<br>
• Columns: metabolites<br>
• File format: .xlsx or .csv<br>
### (2) Target group matrix
• Rows: disease samples<br>
• Columns: metabolites (must match with reference )<br>
• File format: .xlsx or .csv<br>
Notes: Metabolite names (columns) must be identical and in the same order in both matrices.<br>

## 3. Key Parameters
• athr : Z-score threshold for edge selection (e.g., 1.64 ≈ p < 0.1)<br>
• zthr : Driver identification threshold<br>
• m /s :  Mean and SD of global edge distribution (for normalization)<br>
• P_mean_edge/N_mean_edge : Mean edge count used for sparsity control<br>

## 4. How to Run ssNetShift (Minimal Reproducible Workflow)
The core implementation is provided in ssNetShift.py. To reproduce the analysis, follow the steps below:<br>
### (1) Prepare input matrices
Place the following files in your working directory:<br>
• N.xlsx → reference group (e.g., healthy controls)<br>
• P.xlsx → target group (e.g., disease samples)<br>
 
### (2) Set parameters inside ssNetShift.py
Open ssNetShift.py and specify:<br>
• File paths (resload)<br>
• Z-score threshold (thr = 1.64, corresponding to p < 0.1)<br>
• Sparsity parameter (P_mean_edge)<br>
• Normalization parameters (m, s)<br>
 
### (3) Execute the script
python ssNetShift.py<br>
 
### (4) Output
This file contains:<br>
• single sample driving results_P.xlsx  （Single-sample network metrics (disease group)<br>
• single sample driving results_N.xlsx   （Single-sample network metrics (reference group)<br>
• NESH_P.xlsx  （NESH matrix (disease group) <br>
• DeltaB_P.xlsx （Betweenness change matrix) <br>
• NESH_zscore_P.xlsx （Z-score matrix）<br>
• Driver_metabolites.xlsx （Final binary driver matrix）<br>
