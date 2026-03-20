# read in UKESM HTHH-Moc exp2a simulations 

import numpy as np
import matplotlib.pyplot as plt
import xarray as xr
import glob
import pandas as pd
import os

# read in processed zonal mean data
pathin = '/nfs/b0140/Users/earxzho/HT-UKESM/'
# da_hunga = xr.open_dataset(pathin + 'TongaMIP.UKESM.Hunga.vmrn2o.nc')['vmrn2o']
# da_control = xr.open_dataset(pathin + 'TongaMIP.UKESM.control.vmrn2o.nc')['vmrn2o']

# print(da_hunga)

cntlfiles = sorted(glob.glob(pathin+'/temp/*.Control.monthly.vmro3.*_fixed.nc'))
hungafiles = sorted(glob.glob(pathin+'/temp/*.LowAlt.monthly.vmro3.*_fixed.nc'))
# Now merge
ds_merged_cntl = xr.open_mfdataset(cntlfiles, combine='by_coords')
ds_merged_hunga = xr.open_mfdataset(hungafiles, combine='by_coords')
print(ds_merged_hunga['vmro3'])


plt.ion()
fig1=plt.figure(1,figsize=(10,5))
plt.clf()
# ax1=fig1.add_subplot(131)
# convert unit to ppb
ds_merged_cntl['vmro3'] = ds_merged_cntl['vmro3']*1.e6
ds_merged_hunga['vmro3'] = ds_merged_hunga['vmro3']*1.e6

diff = (ds_merged_hunga['vmro3'] - ds_merged_cntl['vmro3'])
ax3=fig1.add_subplot(121)
cs1 = diff.mean('time').plot(x='latitude',y='pressure',
                       yscale='log',yincrease=False,
                       cmap = 'coolwarm',
                       add_colorbar=False,
                       ax=ax3)
diff.mean('time').squeeze().plot.contour(x='latitude',y='pressure',
                                         yscale='log', yincrease=False,
                                        levels=[-0.3,-0.2,-0.1,0.1,0.2,0.3],
                                        colors='k',linewidth=0.5,
                                        ax=ax3)
cbar = plt.colorbar(cs1,orientation='vertical')
cbar.ax.set_ylabel(' $\Delta$ O$_3$ [ppmv]',fontsize=13,labelpad=2)
# do a similar plot but as percentage difference
ax4=fig1.add_subplot(122)
diff_percentage =  (ds_merged_hunga['vmro3']/ds_merged_cntl['vmro3']-1)*100.
cs2 = diff_percentage.mean('time').plot(x='latitude',y='pressure',
                        cmap = 'coolwarm',
                        levels= np.arange(-10,10.5,1),
                       yscale='log',yincrease=False,
                       add_colorbar=False,
                       ax=ax4)
cn2 = diff_percentage.mean('time').squeeze().plot.contour(x='latitude',y='pressure',
                                         yscale='log', yincrease=False,
                                        levels=[-6,-4,-2,2,4,6],
                                        colors='k',linewidths=0.5,
                                        ax=ax4)
plt.clabel(cn2, cn2.levels, fontsize=10,inline=1,zorder =10,use_clabeltext=True,colors='k')                                   
cbar = plt.colorbar(cs2,orientation='vertical',ticks=[-6,-4,-2,0,2,4,6])
cbar.ax.set_ylabel(' $\Delta$ O$_3$ [%]',fontsize=13,labelpad=2)

for ax in [ax3,ax4]:
    ax.set_ylim([200,1])
    ax.set_ylabel('pressure [hPa]')
    ax.set_xlabel('latitude [degree]')
    ax.set_title('')
# plt.gca().invert_yaxis()
# plt.yscale('log')
# plt.yticks([100,50,10],[100,50,10])
# plt.ylim([100,1])

plt.subplots_adjust(bottom=0.05, left=.1, right=0.95, top=0.95, wspace=0.3)
plotpath = '/nfs/see-fs-01_users/earxzho/HT-UKESM/figure'
plt.savefig(os.path.join(plotpath, "UKESM-o3.png"),bbox_inches="tight")


# Antarctic [-90,-70] ozone depletion
SHpol = diff.sel(latitude=slice(-90,-70)).mean('latitude')#.sel(time=slice(None,'2023-09'))
SHpol_percentage = diff_percentage.sel(latitude=slice(-90,-70)).mean('latitude')#.sel(time=slice(None,'2023-09'))
print(SHpol)
fig2=plt.figure(2,figsize=(5,5))
plt.clf()
ax1=fig2.add_subplot(111)
cs = SHpol_percentage.plot(x='time',y='pressure',
           yscale='log', yincrease=False, ylim=[300,10],
           levels = np.arange(-20,20.5,1),extend='both',
           add_colorbar=False,ax=ax1,
           ) 
cn = SHpol_percentage.squeeze().plot.contour(x='time',y='pressure',
                                         yscale='log', yincrease=False,
                                        levels=[-20,-18,-15,-10,-5,5,10,15],
                                        colors='k',linewidths=0.5,
                                        ax=ax1)
plt.clabel(cn, cn.levels, fontsize=10,inline=1,zorder =10,use_clabeltext=True,colors='k') 
cbar = plt.colorbar(cs,orientation='vertical',ticks=[-20,-15,-10,-5,0,5,10,15,20])
cbar.ax.set_ylabel(' $\Delta$ O$_3$ [%]',fontsize=13,labelpad=2)
# ax.set_ylim([200,1])
plt.title('')


plt.savefig(os.path.join(plotpath, "UKESM-o3-SHpol-2024.png"),bbox_inches="tight")







