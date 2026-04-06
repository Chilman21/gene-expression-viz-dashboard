import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from utils import load_data, get_correlation

st.title("Gene Expression Visualization Dashboard")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:

    df = load_data(uploaded_file)

    st.subheader("Raw Data")
    st.write(df)

    # set gene as index
    df_indexed = df.set_index("Gene") 

    # Heatmap
    st.subheader("Heatmap")
    fig1, ax1 = plt.subplots()
    sns.heatmap(df_indexed, cmap="coolwarm", annot=True, ax=ax1)
    st.pyplot(fig1)

    # Boxplot
    st.subheader("Boxplot")
    fig2, ax2 = plt.subplots()
    sns.boxplot(data=df_indexed.T, ax=ax2)
    st.pyplot(fig2)

    # Violin Plot ✅ FIXED
    st.subheader("Violin Plot")
    fig3, ax3 = plt.subplots()
    sns.violinplot(data=df_indexed.T, ax=ax3)
    st.pyplot(fig3)

    # Correlation Heatmap
    st.subheader("Correlation Heatmap")
    corr = get_correlation(df)
    fig4, ax4 = plt.subplots()
    sns.heatmap(corr, cmap="viridis", annot=True, ax=ax4)
    st.pyplot(fig4)