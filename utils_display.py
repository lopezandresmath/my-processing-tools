import pandas as pd
from IPython.display import display, HTML

pd.set_option('display.max_columns', None)
pd.set_option('display.expand_frame_repr', False)


def display_df(df: pd.DataFrame | pd.Series, height: int = 400, limit: bool = False) -> None:
    """Display a DataFrame (or Series) inside a scrollable box.
    Shows all rows by default; with limit=True shows pandas' usual truncated view."""
    if isinstance(df, pd.Series):
        df = df.to_frame(name=df.name if df.name is not None else "value")
    max_rows = pd.get_option('display.max_rows') if limit else None
    display(HTML(f"<div style='height: {height}px; overflow-y: auto;'>{df.to_html(max_rows=max_rows)}</div>"))


def info_df(df: pd.DataFrame) -> pd.DataFrame:
    """Table version of df.info(), with nulls, % nulls and unique values."""
    n = len(df)
    summary = pd.DataFrame({
        "dtype": df.dtypes.astype(str),
        "non_null": df.notna().sum(),
        "null": df.isna().sum(),
        "null_%": (df.isna().mean() * 100).round(2),
        "unique": df.nunique(),
        "sample": df.apply(lambda c: c.dropna().iloc[0] if c.notna().any() else None),
    })
    summary.index.name = f"column ({n:,} rows)"
    return summaryimport pandas as pd
from IPython.display import display, HTML

pd.set_option('display.max_columns', None)
pd.set_option('display.expand_frame_repr', False)


def display_df(df: pd.DataFrame | pd.Series, height: int = 400, limitar: bool = False) -> None:
    """Muestra el DataFrame en una caja con scroll.
    Por defecto muestra todas las filas; con limitar=True muestra el resumen normal de pandas."""
    if isinstance(df, pd.Series):
        df = df.to_frame(name=df.name if df.name is not None else "valor")
    max_rows = pd.get_option('display.max_rows') if limitar else None
    display(HTML(f"<div style='height: {height}px; overflow-y: auto;'>{df.to_html(max_rows=max_rows)}</div>"))