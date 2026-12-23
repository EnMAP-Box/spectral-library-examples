# Example *Savanna*

The [SVC folder](input/svc/) contains 89 measurement made with a Spectra Vista Coorporation (SVC)
HR-1024i in Namibia. The measurements have been done with a 4° foreoptic and are stored in `*.sig` text files. Each file
contains the radiance values of the last white reference, the radiance values of the target, and the resulting
reflectance (%). The `*.sig` files where loaded without preprocessing and hence include values from overlapping detector
wavelengths.

Additionally, `*.sig.jpg` files contains the picture that was made by the instrument, showing the measured surface.

## Import into EnMAP-Box

The EnMAP-Box adds the *Import Spectral Profiles* algorithm to QGIS. It can be used from a command line, or from the
QGIS / EnMAP-Box processing toolbox to import the spectral profiles.

Assuming the EnMAP-Box is installed into the QGIS user profile names *enmapbox*, the profiles can be imported from the
command line as:

```bash
mkdir -p output
qgis_process --profile enmapbox run enmapbox:importspectralprofiles -- \
  INPUT="input/svc" \
  INPUT_TYPE='SVC' \
  OUTPUT=output/savanna_speclib.gpkg
```

If you have opened the QGIS / EnMAP-Box desktop, the algorithm is available in the processing toolbox.

![](.assets/img_processing_dialog.png)

The created file, e.g. `output/savanna_speclib.gpkg`, contains the 98 sampled points and their profiles.

![](.assets/img_outputs_enmapbox.png)


