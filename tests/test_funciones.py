from src.funciones_limpieza_eda import conversion_rate
import pandas as pd
def test_rate(): assert conversion_rate(pd.Series([1,0]))==0.5
