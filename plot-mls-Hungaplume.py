import numpy as np
import xarray as xr
import matplotlib.pyplot as plt
import matplotlib.colors as colors
from cmcrameri import cm
import os
import pandas as pd
import matplotlib.dates as mdates

def truncate_colormap(cmap, minval=0.0, maxval=1.0, n=150):
    new_cmap = colors.LinearSegmentedColormap.from_list(
        'trunc({n},{a:.2f},{b:.2f})'.format(n=cmap.name, a=minval, b=maxval),
        cmap(np.linspace(minval, maxval, n)))
    return new_cmap

cmap = plt.get_cmap(cm.cork)
new_cmap = truncate_colormap(cmap, 0.38, 1.)

#  #------------------Parameters for PLOT ---------------------------#
params = {'legend.fontsize':17,
         'axes.labelsize':17,
         'axes.titlesize':22,
         'xtick.labelsize':17,
         'ytick.labelsize':17}
plt.rcParams.update(params)
# plt.rcParams["font.family"] = "Times New Roman"

###########################################################################
# Load data
###########################################################################
species="H2O"
vstring="V5"
mlspath = "/nfs/see-fs-01_users/earxzho/HT-SWV/src/MLS/"

ds_v5 = xr.open_dataset(mlspath + "l2gpts_"+species+"_"+vstring+"_unfilt_18May2025.nc")
da_v5 = ds_v5['L2GPzm']
da_v5 = da_v5*1.e6 #unit:ppmv
days_since_1993_v5 = ds_v5['Time']
start_date = pd.to_datetime('1993-01-01')
date_array_v5 = start_date + pd.to_timedelta(days_since_1993_v5.values, unit='D')
da_v5['Time']=date_array_v5
# zeta = anm_mm_v4.zeta
# plev = 10**(-zeta.isel(zeta=18))

# calculate daily H2O anomalies
ystr=2005
yend = 2020
clm_v5 = da_v5.sel(Time=slice(f'{ystr}-01-01',f'{yend}-12-31')).groupby('Time.dayofyear').mean(dim='Time')
anom_v5 = da_v5 - clm_v5.sel(dayofyear=da_v5['Time.dayofyear'])
anom_v5_mm = anom_v5.resample(Time='1M').mean()
# Global mean
h2o_globalm_v5 = anom_v5_mm.mean('Latitude')

# h2o_globalm_v5 = h2o_globalm_v5.rolling(Time=30,center=True).mean()
plt.ion()
fig1=plt.figure(1,figsize=(10,5))
plt.clf()
ax1=fig1.add_subplot(111)
levelsIn_diff = np.arange(-2,2.1,0.2)
levelsCn = [-10000,1,10000]
cs1 =h2o_globalm_v5.sel(Time=slice('2022-01','2024-01')).plot.contourf(x='Time',y='zeta',ylim=[-2,-1],
                                  cmap='BrBG',levels=levelsIn_diff,yincrease=False,ax=ax1,add_colorbar=False,extend='max')
cn1 =h2o_globalm_v5.sel(Time=slice('2022-01','2024-01')).plot.contour(ax=ax1,x='Time',y='zeta',ylim=[-2,-1],
                                  levels=levelsCn,linewidths=1.,colors='k')  
# plt.clabel(cn1, cn1.levels, fontsize=10,inline=1,zorder =10,use_clabeltext=True,colors='k')    

# plt.subplots_adjust(bottom=0.05, left=.01, right=0.95, top=0.95)
# cbar_ax1 = plt.axes([0.98, 0.1, 0.015, 0.8])   # left,bottom,width,height
# ticks = [-2,-1,0,1,2]
# cb1 = fig.colorbar(cs1, cax=cbar_ax1,ticks=ticks, orientation='vertical',label="$\Delta$H$_2$O [ppmv]")#,format=matplotlib.ticker.ScalarFormatter()) #
# cb1.ax.tick_params(labelsize=9) 

yticks = [-np.log10(x) for x in [100,60,40,20,10,1,0.1]]
ax1.set_yticks(yticks,labels=['100','60','40','20','10','1','0.1']) 
ax1.set_ylabel('Pressure [hPa]')
ax1.set_title('MLS')
# Define the date format
lim = [np.datetime64('2021-12-01'),None]
locator = mdates.AutoDateLocator(minticks=4, maxticks=5)
ax1.xaxis.set_major_locator(locator)
# formatter = mdates.ConciseDateFormatter(locator)
# ax1.xaxis.set_major_locator(mdates.MonthLocator(interval=7))
# ax1.xaxis.set_major_formatter(formatter)
ax1.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
ax1.set_xlim(lim)
ax1.set_xlabel('Time')
ax1.tick_params(axis='x',rotation=0)    
# plt.subplots_adjust(bottom=0.05, left=.01, right=0.95, top=0.95, hspace=.01,wspace=0.01)

# plot colorbar
cbar_ax1 = plt.axes([0.93, 0.1, 0.01, 0.8])   # left,bottom,width,height
ticks = np.arange(-2,2.2,0.4)
cb1 = fig1.colorbar(cs1, cax=cbar_ax1,ticks=ticks, orientation='vertical',label='H$_2$O anomaly [ppmv]')#,format=matplotlib.ticker.ScalarFormatter()) #
cb1.ax.tick_params(labelsize=17) 
cb1.ax.tick_params(rotation=0)
cb1.ax.minorticks_off()
plotpath = '/nfs/see-fs-01_users/earxzho/HT-UKESM/figure'
plt.savefig(os.path.join(plotpath, "MLS-h2ovmr-plume.png"),bbox_inches="tight",dpi=600)