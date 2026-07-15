import pandas as pd
def conversion_rate(s): return float(s.mean()) if len(s) else float("nan")
def build_age_group(s): return pd.cut(s,[0,30,40,50,60,120],labels=["<30","30-39","40-49","50-59","60+"],include_lowest=True)
