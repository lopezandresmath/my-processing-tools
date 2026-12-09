import pandas as pd
import uuid
from IPython.display import display, HTML

pd.set_option('display.max_columns', None)
pd.set_option('display.expand_frame_repr', False)


def display_df(df: pd.DataFrame | pd.Series, height: int = 400, limit: bool = False) -> None:
    """Display a DataFrame (or Series) inside a scrollable box with a frozen header.
    Shows all rows by default; with limit=True shows pandas' usual truncated view."""
    if isinstance(df, pd.Series):
        df = df.to_frame(name=df.name if df.name is not None else "value")
    max_rows = pd.get_option('display.max_rows') if limit else None

    box_id = f"df-{uuid.uuid4().hex[:8]}"
    style = f"""
    <style>
      #{box_id} thead {{
        position: sticky;
        top: 0;
        z-index: 1;
        background-color: var(--colab-primary-surface-color, #fff);
      }}
    </style>
    """
    table = df.to_html(max_rows=max_rows)
    display(HTML(f"{style}<div id='{box_id}' style='max-height: {height}px; overflow: auto;'>{table}</div>"))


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
    return summary