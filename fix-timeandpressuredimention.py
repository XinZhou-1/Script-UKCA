#before running this script, I've used the shell script 'processdata.sh' to produce 
# zonal mean files, which are used in this script.
import glob
import pandas as pd
import xarray as xr
import numpy as np
# List your files in order
pathin = '/nfs/b0140/Users/earxzho/HT-UKESM/'
var = 'vmro3'#'vmrn2o','ageofair','vmrh2o'

cntlfiles = sorted(glob.glob(pathin+'/temp/*.Control.monthly.'+var+'.*.nc'))
hungafiles = sorted(glob.glob(pathin+'/temp/*.LowAlt.monthly.'+var+'.*.nc'))
# print(cntlfiles)

# read a daily file for pressure
dirCNTL = '/nfs/b0196/Users/amtgwm/GLOMAP_output/AEROCOM_CMOR_CF_ncdf_files_UKESM1pt1' + '/HTHHMOCexpt2a_HungaCntrlRun-UKEdn636N96L85_120dy11Jan22to20Dec23_xHTdiags_19Mar2025'
dailyfiles = glob.glob(dirCNTL+'/*.pressure.*.nc')
print('reading pressure variable from the daily pressure file: '+ dailyfiles[0])
pressure = xr.open_dataset(dailyfiles[0])['pressure'].mean(axis=(0,2,3))
print(pressure)



for files in [cntlfiles,hungafiles]:
    # Create a time array (e.g., monthly from Jan 2000)
    start = pd.Timestamp('2022-03-15')  # adjust as needed
    times = pd.date_range(start, periods=len(files), freq='MS') + pd.Timedelta(days=14)  # middle of month
    fixed_files = []
    for i, f in enumerate(files):
        print('processing '+f)
        ds = xr.open_dataset(f)
        # Add a new time dimension if missing
        ds = ds.expand_dims({'time': [times[i]]})
        latitudes = np.linspace(-90,90,ds.dims['y'])

        # assign pressure level to monthly merged array
        ds = ds.assign_coords({
            'pressure':('niv',pressure.values/100),
            'latitude':('y',latitudes)
            })
        ds = ds.swap_dims({'niv':'pressure','y':'latitude'})
        # ds = ds.drop_vars('niv')

        outname = f.replace('.nc', '_fixed.nc')
        ds.to_netcdf(outname)
        fixed_files.append(outname)