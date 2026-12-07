from pathlib import Path
import imdlib as imd
IN_DIR = "/Users/snehasinha/INR compression/rain"           
OUT_DIR = Path("data_csv")
OUT_DIR.mkdir(exist_ok=True)

for year in range(1901, 2025):
    f = Path(IN_DIR) / f"{year}.grd"
    if not f.exists():
        print(f"{year}: missing, skipped")
        continue
    out = OUT_DIR / f"RF25_ind{year}.csv"
    if out.exists():
        continue                # resume support
    ds = imd.open_data("rain", year, year, "yearwise", "rain").get_xarray()
    ds = ds.where(ds > -900)    # safety: -999 -> NaN (imdlib usually does this already)
    df = ds.to_dataframe().reset_index()
    df = df.dropna(subset=["rain"])          # drops ocean / outside-India cells
    df.to_csv(out, index=False, float_format="%.2f")
    print(f"{year} -> {out.name}: {len(df):,} rows")

    print(ds)
    print(float(ds.rain.min()), float(ds.rain.max()))