%%writefile app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="TIME-Insight", page_icon="🧬", layout="wide")
st.title("🧬 TIME-Insight: Tumor Immune Microenvironment Analyzer")
st.write("Upload your bulk RNA-seq expression data (CSV) to predict the tumor immune phenotype.")
st.markdown("---")
st.header("1. Input Data")
uploaded_file = st.file_uploader("Choose a CSV file (requires: Patient, CD8A, GZMA, PRF1, ACTA2, FAP, COL1A1)", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.success("File uploaded successfully!")
else:
    st.info("No file uploaded. Using simulated dummy data for demonstration.")
    data = {
        'Patient': ['Patient_A', 'Patient_B', 'Patient_C', 'Patient_D'],
        'CD8A': [150, 20, 300, 120],
        'GZMA': [80, 10, 200, 90],
        'PRF1': [100, 15, 250, 110],
        'ACTA2': [20, 15, 10, 150],
        'FAP': [10, 20, 15, 180],
        'COL1A1': [30, 25, 20, 200]
    }
    df = pd.DataFrame(data)

st.dataframe(df)
st.header("2. Analysis Results")
immune_genes = ['CD8A', 'GZMA', 'PRF1']
stromal_genes = ['ACTA2', 'FAP', 'COL1A1']

if all(gene in df.columns for gene in immune_genes + stromal_genes) and 'Patient' in df.columns:
    df['Immune_Score'] = df[immune_genes].mean(axis=1)
    df['Stromal_Score'] = df[stromal_genes].mean(axis=1)

    def predict_phenotype(row):
        if row['Immune_Score'] >= 100 and row['Stromal_Score'] < 50:
            return 'Inflamed'
        elif row['Immune_Score'] >= 100 and row['Stromal_Score'] >= 50:
            return 'Immune-Excluded'
        else:
            return 'Immune-Desert'

    df['Phenotype'] = df.apply(predict_phenotype, axis=1)
    st.write("Calculated Scores and Predicted Phenotypes:")
    st.dataframe(df[['Patient', 'Immune_Score', 'Stromal_Score', 'Phenotype']])

    st.header("3. Phenotype Distribution (Scatter Plot)")
    fig, ax = plt.subplots(figsize=(8, 6))
    colors = {'Inflamed': '#2ca02c', 'Immune-Excluded': '#ff7f0e', 'Immune-Desert': '#d62728'}
    for phenotype in df['Phenotype'].unique():
        subset = df[df['Phenotype'] == phenotype]
        ax.scatter(subset['Stromal_Score'], subset['Immune_Score'], label=phenotype, color=colors.get(phenotype, 'blue'), s=150, edgecolors='black')
    ax.axhline(y=100, color='gray', linestyle='--', alpha=0.6)
    ax.axvline(x=50, color='gray', linestyle='--', alpha=0.6)
    ax.set_xlabel('Stromal Score')
    ax.set_ylabel('Immune Score')
    ax.set_title('Tumor Immune Microenvironment Phenotypes')
    ax.legend()
    st.pyplot(fig)
    st.success("Analysis Complete!")
else:
    st.error("Error: The uploaded file is missing required columns.")