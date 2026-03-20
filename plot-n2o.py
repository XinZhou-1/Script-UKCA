# read in UKESM HTHH-Moc exp2a simulations 

import numpy as np
import matplotlib.pyplot as plt
import xarray as xr
import glob
import pandas as pd
import os

dirIn = '/nfs/b0196/Users/amtgwm/GLOMAP_output/AEROCOM_CMOR_CF_ncdf_files_UKESM1pt1'
dirHunga = dirIn + '/HTHHMOCexpt2a_Hunga25to30km-UKEdn612N96L85_120dy11Jan22to20Dec23_xHTdiags_03Mar2025'
dirCNTL = dirIn + '/HTHHMOCexpt2a_HungaCntrlRun-UKEdn636N96L85_120dy11Jan22to20Dec23_xHTdiags_19Mar2025'
monthly_subdir = '/UKESMdn612N96L85_MonthlyMeans_Mar22toNov23_uploaded11Mar2025'
daily_subdir = '/UKESMdn612N96L85_DailyMeans_10Jan22to20Dec23_uploaded03Mar2025'

var = ['vmrn2o']

# fnames = glob.glob(dirHunga+monthly_subdir+'/*vmrn2o*.nc')
# print(fnames)

# read in processed zonal mean data
pathin = '/nfs/b0140/Users/earxzho/HT-UKESM/'
# da_hunga = xr.open_dataset(pathin + 'TongaMIP.UKESM.Hunga.vmrn2o.nc')['vmrn2o']
# da_control = xr.open_dataset(pathin + 'TongaMIP.UKESM.control.vmrn2o.nc')['vmrn2o']

# print(da_hunga)

cntlfiles = sorted(glob.glob(pathin+'/temp/*.Control.monthly.vmrn2o.*_fixed.nc'))
hungafiles = sorted(glob.glob(pathin+'/temp/*.LowAlt.monthly.vmrn2o.*_fixed.nc'))
# Now merge
ds_merged_cntl = xr.open_mfdataset(cntlfiles, combine='by_coords')
ds_merged_hunga = xr.open_mfdataset(hungafiles, combine='by_coords')
print(ds_merged_hunga['vmrn2o'])

# read a daily file for pressure
# dailyfiles = glob.glob(dirCNTL+'/*.pressure.*.nc')
# print('reading pressure variable from the daily pressure file: '+ dailyfiles[0])
# pressure = xr.open_dataset(dailyfiles[0])['pressure'].mean(axis=(0,2,3))
# print(pressure)

# assign pressure level to monthly merged array
# for ds in [ds_merged_cntl,ds_merged_hunga]:
#     ds = ds.assign_coords(pressure=('niv',pressure.values))
#     ds = ds.swap_dims({'niv':'pressure'})
#     ds = ds.drop_vars('niv')
plt.ion()
fig1=plt.figure(1,figsize=(10,5))
plt.clf()
# ax1=fig1.add_subplot(131)
# convert unit to ppb
ds_merged_cntl['vmrn2o'] = ds_merged_cntl['vmrn2o']*1.e9
ds_merged_hunga['vmrn2o'] = ds_merged_hunga['vmrn2o']*1.e9
# ds_merged_cntl['vmrn2o'].mean('time').plot(x='latitude',y='pressure',
#                                           yscale='log',yincrease=False,
#                                           ax=ax1)

# ax2=fig1.add_subplot(132)
# ds_merged_hunga['vmrn2o'].mean('time').plot(x='latitude',y='pressure',
#                                             yscale='log',yincrease=False,
#                                             ax=ax2)

diff = (ds_merged_hunga['vmrn2o'] - ds_merged_cntl['vmrn2o'])
ax3=fig1.add_subplot(121)
cs1 = diff.mean('time').plot(x='latitude',y='pressure',
                       yscale='log',yincrease=False,
                       add_colorbar=False,
                       ax=ax3)
diff.mean('time').squeeze().plot.contour(x='latitude',y='pressure',
                                         yscale='log', yincrease=False,
                                        levels=[-10,-5,-1,1,5,10],
                                        colors='k',linewidth=0.5,
                                        ax=ax3)
cbar = plt.colorbar(cs1,orientation='vertical')
cbar.ax.set_ylabel(' $\Delta$ N$_2$O [ppbv]',fontsize=13,labelpad=2)
# do a similar plot but as percentage difference
ax4=fig1.add_subplot(122)
diff_percentage =  (ds_merged_hunga['vmrn2o']/ds_merged_cntl['vmrn2o']-1)*100.
cs2 = diff_percentage.mean('time').plot(x='latitude',y='pressure',
                       yscale='log',yincrease=False,
                       add_colorbar=False,
                       ax=ax4)
cn2 = diff_percentage.mean('time').squeeze().plot.contour(x='latitude',y='pressure',
                                         yscale='log', yincrease=False,
                                        levels=[-10,-5,5,10],
                                        colors='k',linewidth=0.5,
                                        ax=ax4)
plt.clabel(cn2, cn2.levels, fontsize=10,inline=1,zorder =10,use_clabeltext=True,colors='k')                                   
cbar = plt.colorbar(cs2,orientation='vertical')
cbar.ax.set_ylabel(' $\Delta$ N$_2$O [%]',fontsize=13,labelpad=2)

for ax in [ax3,ax4]:
    ax.set_ylim([100,1])
    ax.set_ylabel('pressure [hPa]')
    ax.set_xlabel('latitude [degree]')
    ax.set_title('')
# plt.gca().invert_yaxis()
# plt.yscale('log')
# plt.yticks([100,50,10],[100,50,10])
# plt.ylim([100,1])

plt.subplots_adjust(bottom=0.05, left=.1, right=0.95, top=0.95, wspace=0.3)
plotpath = '/nfs/see-fs-01_users/earxzho/HT-UKESM/figure'
plt.savefig(os.path.join(plotpath, "UKESM-n2o.png"),bbox_inches="tight")



#------------------------------------------------------------------------------------
# do the same for age of air
cntlfiles = sorted(glob.glob(pathin+'/temp/*.Control.monthly.ageofair.*_fixed.nc'))
hungafiles = sorted(glob.glob(pathin+'/temp/*.LowAlt.monthly.ageofair.*_fixed.nc'))
# Now merge
ds_merged_cntl = xr.open_mfdataset(cntlfiles, combine='by_coords')
ds_merged_hunga = xr.open_mfdataset(hungafiles, combine='by_coords')
print(ds_merged_hunga['ageofair'])
fig2=plt.figure(2,figsize=(10,5))
plt.clf()
diff = (ds_merged_hunga['ageofair'] - ds_merged_cntl['ageofair'])
ax3=fig2.add_subplot(111)
diff.mean('time').plot(x='latitude',y='pressure',
                       yscale='log',yincrease=False,
                       ax=ax3)
diff.mean('time').squeeze().plot.contour(x='latitude',y='pressure',
                                         yscale='log', yincrease=False,
                                        levels=[-1,-0.5,-0.1,-0.05,0.05,0.1,0.5,1],colors='k',linewidth=0.5,
                                        ax=ax3)
for ax in [ax3]:
    ax.set_ylim([100,1])
    ax.set_ylabel('pressure [hPa]')
    ax.set_xlabel('latitude [degree]')
    ax.set_title('')

plt.savefig(os.path.join(plotpath, "UKESM-ageofair.png"),bbox_inches="tight")



