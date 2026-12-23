![EnMAP-Box logo beside an aerial illustration of grassland, rock, and water with schematic spectral reflectance curves](banner.png)

# Spectral Library Examples

This repository provides a collection of exemplary spectral libraries, that can be
used to demonstrate features of the EnMAP-Box.

The example (within the `examples/` folder) have been collected by different research groups, in different projects,
using different
methods, instruments and sampling setups.
The data is provided "as is" within a `examples/<example name>/input` directory.

| File / Folder    | Description                                                          |
|------------------|----------------------------------------------------------------------|
| `input`          | Folder with input data, 'as is'                                      |
| `output`         | Folder with data that can be opended in EnMAP-Box                    |
| `description.md` | Description of steps how to import the input data into the EnMAP-Box |
| `.assets`        | Images and other resources used within the `description.md`          |

The `description.md` give a short info on the data and provides a step-to-step guide,
how to import the data into QGIS and the EnMAP-Box. If possible, this includes

* a step-to-step guide using the QGIS / EnMAP-Box GUI
* a CLI script
* a Python script
* (planned) Jupyter notebook

The `output/<name>_speclib.gpkg` is the final product that can contains the profile data and additional information,
like spatial coordinates, profile names and measured values.

## Examples

| Example                          | EnMAP-Box preview                                                                                                                      |
|----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| [Geology](examples/geology/)     | <img src="examples/geology/.assets/img_outputs_enmapbox.png" alt="Geology spectral profiles in EnMAP-Box" width="300">                 |
| [Grassland](examples/grassland/) | <img src="examples/grassland/.assets/img_outputs_enmapbox.png" alt="Grassland spectral profiles in EnMAP-Box" width="300">             |
| [Savanna](examples/savanna/)     | <img src="examples/savanna/.assets/img_outputs_enmapbox.png" alt="Spectral profiles from a Namibian savanna in EnMAP-Box" width="300"> |
| [Soil](examples/soil/)           | <img src="examples/soil/.assets/img_outputs_enmapbox.png" alt="Soil profiles in EnMAP-Box" width="300">                                |
| [Water](examples/water/)         | <img src="examples/water/.assets/img_speclib_enmapbox.png" alt="Water spectral profiles in EnMAP-Box" width="300">                     |
