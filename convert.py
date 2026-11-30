from pathlib import Path
import xarray as xr

IN_DIR = Path("data")
OUT_DIR = Path("data_csv")
OUT_DIR.mkdir(exist_ok=True)

for f in sorted(IN_DIR.glob("RF25_ind*_rfp25.nc")):
    with xr.open_dataset(f) as ds:
        ds = ds.where(ds > -900)          # IMD uses -999 for missing cells
        df = ds.to_dataframe().reset_index()
    df = df.dropna(subset=["RAINFALL"])   # drops ocean / outside-India cells
    out = OUT_DIR / f"{f.stem}.csv"
    df.to_csv(out, index=False)
    print(f"{f.name} -> {out.name}: {len(df):,} rows")