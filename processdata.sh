#!/bin/bash
# this is for Hunga run
# datapath="/nfs/b0196/Users/amtgwm/GLOMAP_output/AEROCOM_CMOR_CF_ncdf_files_UKESM1pt1/HTHHMOCexpt2a_Hunga25to30km-UKEdn612N96L85_120dy11Jan22to20Dec23_xHTdiags_03Mar2025/UKESMdn612N96L85_MonthlyMeans_Mar22toNov23_uploaded11Mar2025"
# this is for control run
datapath="/nfs/b0196/Users/amtgwm/GLOMAP_output/AEROCOM_CMOR_CF_ncdf_files_UKESM1pt1/HTHHMOCexpt2a_HungaCntrlRun-UKEdn636N96L85_120dy11Jan22to20Dec23_xHTdiags_19Mar2025/monthly_NewSet08Jul2025withJanFeb2022included/monthly_originalSetGeneratedMay2025/"

outpath="/nfs/b0140/Users/earxzho/HT-UKESM/temp"
# change to the data directory
cd "$datapath"
# set time
# i=0
# start_year=2022
# start_month=3

for f in $(ls *vmro3.*.nc |sort); do
   echo "Processing $f ..."
   cdo zonmean "$f" "$outpath/zonmean_$f"
   # # calculate year, month
   # year=$((start_year+(start_month+i-1)/12))
   # month=$(( (start_month + i - 1)%12 + 1 ))
   # date=$(printf "%04d-02d-15" $year $month)
   # I was tring to set time axix here, but failed. Now I've done this job in python.
   # cdo settaxis,$date,1mo,1 "$outpath/zonmean_$f" "$outpath/zonmean_${f%.nc}_fixed.nc"
   # i=$((i+1))
done

# cdo mergetime "$outpath/zonmean_*_fixed.nc" "$outpath/merged_zonmean.nc"

echo "Done. Output:$outpath/zonmean_*vmro3*.nc"
