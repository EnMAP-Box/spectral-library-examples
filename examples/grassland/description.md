# Example *Grassland*

These measurements were collected on 30 July 2026 on grassland in Germany.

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

3. ~An image composite of UAV photos made with a DJI Mini 4. The composite was created with WebODM
   (`uav/odm_orthophoto.tif`)~.

## Import into EnMAP-Box

The EnMAP-Box adds the `enmapbox:importspectralprofiles` algorithm to the QGIS processing framework. It reads \*.sig
files and write profiles and additional data into a vector file, which can be opened in QGIS / EnMAP-Box. It is
recommended to use a GeoPackage as vector output format.

The `enmapbox:importspectralprofiles` algorithm can be used

* from a command line:

    ```bash
    mkdir -p output
    qgis_process --profile enmapbox run enmapbox:importspectralprofiles -- \
      INPUT="$PWD/input/svc" \
      INPUT_TYPE=SVC \
      OUTPUT=output/grassland_speclib.geojson
    ```

* from Python, e.g. using the QGIS Python console:

  see [import_profiles.py](import_profiles.py)

* from the QGIS/EnMAP-Box processing toolbox:

  ![Import spectral profiles in QGIS](.assets/img_processingalg_gui.png)

## View the imported profiles

Open `output/grassland_speclib.geojson` in QGIS or EnMAP-Box. Each of the 340 features
represents one signature and includes the following properties.

| Fields                 | Contents                                         |
|------------------------|--------------------------------------------------|
| `reference`, `target`  | White-reference and target radiance profiles     |
| `reflectance`          | Reflectance profile in percent                   |
| `timeR`, `timeT`       | Reference and target measurement times           |
| `gpsTimeR`, `gpsTimeT` | Reference and target GPS times                   |
| `name`, `path`         | Signature filename and path                      |
| `metadata`             | Instrument settings and other header information |
| `picture`              | Path to the matching photograph                  |

![Spectral library fields in QGIS](.assets/img_output_fields.png)

Keep `grassland_speclib.qml` beside the GeoJSON. This file configures the spectral profile widgets
and the image attachment widget that is used to display the files specified in the `picture` field.

![Editor widgets in QGIS](.assets/img_editorwidgets_qgis.png)

In EnMAP-Box, select points in the map to compare their spectra in the Spectral Library Viewer.
The yellow reflectance profiles below have been selected in the spectral library plot window.
The corresponding positions are visible in the Map View and show the locations, where the white reference panel was
measured as a target.

![Selected grassland profiles in EnMAP-Box](.assets/img_outputs_enmapbox.png)
