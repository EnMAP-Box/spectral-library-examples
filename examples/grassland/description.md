# Example *Grassland*

This data has been collected on 30. Jun 2026 on a grassland in Germany.

The input folder contains the following datasets:

1. The measurements made with a Spectral Vista Coorporation HR-1024i (`svc/*_moc.sig`). These files can be opened with a
   standard text editor, and each contains the radiance measured for the most-recent white-reference, those measured
   for the target, and the resulting reflectance. The spectral overlap between the VISNIR and SWIR of the instrument has
   been already removed.

   A single `*.sig` looks like:

     ````text
     /*** Spectra Vista SIG Data ***/
   name= 260730_1019_R001_T002.sig
   instrument= HI: A232152 (HR-1024i)
   integration= 10.0, 40.0, 10.0, 150.0, 40.0, 10.0
   scan method= Time-based, Time-based
   scan coadds= 500, 116, 392, 33, 116, 392
   scan time= 5, 5
   scan settings= AI, AI
   external data set1= 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
   external data set2= 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
   external data dark= 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
   external data mask= 0
   optic= LENS14(5), LENS14(5)
   temp= 30.7, -5.1, -9.8, 31.0, -5.1, -10.4
   vis detector temp= 30.7, 31.0
   battery= 8.11, 8.10
   error= 0, 0
   units= Radiance, Radiance
   time= 30.07.2026 10:19:17, 30.07.2026 10:19:42
   longitude= 01230.3658E     , 01230.3657E     
   latitude= 5217.5823N      , 5217.5822N      
   gpstime= 081921.000      , 081946.000      
   comm= SIG file reprocesed for matching/overlap;
   memory slot= 1, 2
   factors= 1.092, 1.028, 1.028 [Overlap: Remove @ 990,1900, Matching Type: Reflectance @ 968 - 1008 / NIR-SWIR On]1.073, 1.012, 1.000 [Overlap: Preserve, Matching Type: None]
   inclinometer x offset= -1, 0
   inclinometer y offset= 0, 4
   data= 
   338.5  63231.17  423.65  0.67
   340.0  67042.18  464.05  0.69
   341.4  70761.97  471.92  0.67
   342.9  71638.82  479.63  0.67
   344.3  73375.58  488.90  0.67
     ````

2. Pictures which have been made with HR-1024i during the measurements (`svc/*.sig.jpg `).
   These pictures can be used understand which surfaces or species have been measured.

   The picture for the *.sig file above is: ![](examples/grassland/input/svc/260730_1019_R001_T002.sig.jpg)

3. An image composite of UAV photos made with a DJI Mini 4. The composite was created with WebODM
   (`uav/odm_orthophoto.tif`).

# How to import the spectral profiles into the EnMAP-Box

The EnMAP-Box adds the `enmapbox:importspectralprofiles` algorithm to the QGIS processing framework. It reads \*.sig
files and write profiles and additional data into a vector file, which can be opened in QGIS / EnMAP-Box. It is
recommended to use a GeoPackage as vector output format.

The `enmapbox:importspectralprofiles` algorithm can be used

* from a command line (CLI): `qgis_process 'enmapbox:importspectralprofiles'`
  (see import_profiles.sh)

* from Python (see import_profiles.py)
* from the QGIS/EnMAP-Box graphical user interface:

  ![Screenshot import spectral profiles algorithm in QGIS GUI](.assets/img_processingalg_gui.png)

The output created by the algorithm consists of a `grassland_speclib.gpkg` and an auxiliary `grassland_speclib.qml`
file.
The `grassland_speclib.gpkg` contains the data that was read from the *.sig files, which is stored in the following
fields:

![](.assets/img_spectral_library_fields.png)

| Id | Name          | Type             | Comment                                |
|---:|---------------|------------------|----------------------------------------|
|  0 | `fid`         | Integer (64 bit) |                                        |
|  1 | `reference`   | Map              | contains white ref. profiles           |
|  2 | `target`      | Map              | contains target profiles               |
|  3 | `reflectance` | Map              | contains reflectance profiles          |
|  4 | `timeR`       | Text (string)    | time of white ref. profile             |
|  5 | `timeT`       | Text (string)    | time of target profiles                |
|  6 | `name`        | Text (string)    | name of *.sig file                     |
|  7 | `path`        | Text (string)    | path of *.sig file                     |
|  8 | `metadata`    | Map              | *.sig file content except profile data |
|  9 | `gpsTimeR`    | Text (string)    | gps time of white ref. profiles        |
| 10 | `gpsTimeT`    | Text (string)    | gps time of target profiles            |
| 11 | `picture`     | Text (string)    | path to *.sig.jpg file                 |

The `grassland_speclib.qml` contains styling information for QGIS / EnMAP-Box.
It tells QGIS that

- the fields “reference”, “target”, and “reflectance” contain spectral profiles and should therefore be displayed using
  a special widget that displays profiles
- the field "picture" contains a path to an image file and should therefore be displayed using the image attachment
  widget:

![](.assets/img_editorwidgets_qgis.png)

Opening the `grassland_speclib.qml` within the EnMAP-Box allows to show the profiles of multiple features / location
within a Spectral Library Viewer, and their coordinates in a Map View:

![](.assets/img_outputs_enmapbox.png)

The selected profiles (yellow color) are reflectance profiles, where the white reference panel was measured as a target.
