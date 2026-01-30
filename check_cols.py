import pandas as pd

try:
    df = pd.read_csv("download/OFFSIDES.csv.xz", compression="xz", nrows=5)
    print("OFFSIDES columns:", df.columns.tolist())
    
    df2 = pd.read_csv("download/TWOSIDES.csv.xz", compression="xz", nrows=5)
    print("TWOSIDES columns:", df2.columns.tolist())
except Exception as e:
    print(e)
