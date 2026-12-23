# Example *Geology*

The exemplary profiles in `input/EnMAP_Speclib` were kindly provided by [Saeid Asadzadeh](mailto:saeid@gfz.de) from
the [GFZ Helmholtz Centre for Geosciences](https://www.gfz.de/).

The profiles are stored using the
popular [ENVI File format](https://www.nv5geospatialsoftware.com/docs/enviheaderfiles.html#HeaderFields). The data is
stored in two files. The binary file [`input/EnMAP_Speclib`](input/EnMAP_Speclib) contains the profile values, while the
header text file [`input/EnMAP_Speclib.hdr`](input/EnMAP_Speclib.hdr) contains additional information, like the profile
names, here called *spectra names*.

## Import into EnMAP-Box

The EnMAP-Box adds the `enmapbox:importspectralprofiles` algorithm to the QGIS processing framework. It can be sued to
write the profiles of an ENVI Spectral Library into a vector file that can be opened in QGIS /
EnMAP-Box. Similar to the "grassland" example, the algorithm can be used

* from command line (CLI), where the EnMAP-Box is installed to the QGIS user profile "enmapbox":
  ````bash
  qgis_process --profile enmapbox \
      run enmapbox:importspectralprofiles -- \
      INPUT=input/EnMAP_Speclib \
      OUTPUT=output/geology_speclib.geojson
  ````
* in Python, e.g. from the QGIS Python console:

  see [import_profiles.py](import_profiles.py)

* from QGIS/EnMAP-Box processing toolbox:

  ![img_import_gui.png](.assets/img_import_gui.png)

The created vector layer can be opened in QGIS / EnMAP-Box.

![The imported profiles with the EnMAP-Box](.assets/img_outputs_enmapbox.png)

   


