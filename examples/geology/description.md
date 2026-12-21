# Example *Geology*

The exemplary profiles in `input/EnMAP_Speclib` were kindly provided by [Saeid Asadzadeh](mailto:saeid@gfz.de) from
the [GFZ Helmholtz Centre for Geosciences](https://www.gfz.de/).

The profiles are stored using the
popular [ENVI File format](https://www.nv5geospatialsoftware.com/docs/enviheaderfiles.html#HeaderFields). The data is
stored in two files. The binary file [`input/EnMAP_Speclib`](input/EnMAP_Speclib) contains the profile values, while the
header text file [`input/EnMAP_Speclib.hdr`](input/EnMAP_Speclib.hdr) contains additional information, like the profile
names, here called *spectra names*.

# How to import the spectral profiles into the EnMAP-Box

The EnMAP-Box adds the `enmapbox:importspectralprofiles` algorithm to the QGIS processing framework. It reads ENVI
Spectral Libraries and writes the profiles and auxilliary data into a vector file, which can be opened in QGIS /
EnMAP-Box (similar to the "grassland").

The `enmapbox:importspectralprofiles` algorithm can be used

* from a command line (CLI): `qgis_process 'enmapbox:importspectralprofiles'`
  (see import_profiles.sh)
* from Python (see import_profiles.py)
* from the QGIS/EnMAP-Box graphical user interface:
  ENVI Spectral Libraries can be imported into the EnMAP-Box using the *Import Spectral Library* tool. 


