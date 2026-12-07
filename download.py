
import truststore
truststore.inject_into_ssl()

import imdlib as imd
imd.get_data('rain', 1901, 2024, fn_format='yearwise', file_dir='data')


# Open them and write NetCDF
data = imd.open_data('rain', 1901, 2024, 'yearwise', 'rain_data')
ds = data.get_xarray()          # xarray Dataset (time, lat, lon)
ds.to_netcdf('imd_rain_0.25_1901_2024.nc')