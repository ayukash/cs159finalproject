import pandas as pd

tsv_file_path = 'all.tsv'
df = pd.read_csv(tsv_file_path, sep='\t')
print(df.head())