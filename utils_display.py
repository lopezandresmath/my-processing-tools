import pandas as pd
from IPython.display import display, HTML

pd.set_option('display.max_columns', None)
pd.set_option('display.expand_frame_repr', False)
pd.set_option('display.max_rows', None)


def display_df(df: pd.DataFrame | pd.Series, height: int = 400) -> None:
    if isinstance(df, pd.Series):
        df = df.to_frame(name=df.name if df.name is not None else "valor")
    display(HTML(f"<div style='height: {height}px; overflow-y: auto;'>{df.to_html()}</div>"))