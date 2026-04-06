import pandas as pd 

def load_data(file):
    return pd.read_csv(file)

def get_correlation(df):
    return df.set_index("Gene").T.corr()
