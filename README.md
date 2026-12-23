![EnMAP-Box logo beside an aerial illustration of grassland, rock, and water with schematic spectral reflectance curves](banner.png)

# Spectral Library Examples

Aim of this repository is to provide a collection of spectral profiles and to demonstrate,
how these can be visualized in QGIS and the EnMAP-Box.

The data in `examples/` has been collected by different research groups, in different projects, using different
methods, instruments and sampling procedures. It is provided "as is".

| File / Folder    | Description                                                          |
|------------------|----------------------------------------------------------------------|
| `input`          | Folder with input data, 'as is'                                      |
| `output`         | Folder with data that can be opended in EnMAP-Box                    |
| `description.md` | Description of steps how to import the input data into the EnMAP-Box |
| `.assets`        | Images and other resources used within the `description.md`          |

The `description.md` give a short info on the data and provides a step-to-step guide,
how to import the data into QGIS and the EnMAP-Box.

* a step-to-step guide using the QGIS / EnMAP-Box GUI
* a CLI script
* a Python script
* (planned) Jupyter notebook

The final product is *\*.gpkg* or *\*.geojson* file with the profile data and all information related to, e.g. spatial
coordinates of the measurement locations, profile names and other attributes measures, e.g. soil organic carbon.

## Examples

| Example                          | EnMAP-Box preview                                                                                                                      |
|----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| [Geology](examples/geology/)     | <img src="examples/geology/.assets/img_outputs_enmapbox.png" alt="Geology spectral profiles in EnMAP-Box" width="300">                 |
| [Grassland](examples/grassland/) | <img src="examples/grassland/.assets/img_outputs_enmapbox.png" alt="Grassland spectral profiles in EnMAP-Box" width="300">             |
| [Savanna](examples/savanna/)     | <img src="examples/savanna/.assets/img_outputs_enmapbox.png" alt="Spectral profiles from a Namibian savanna in EnMAP-Box" width="300"> |
| [Soil](examples/soil/)           | <img src="examples/soil/.assets/img_outputs_enmapbox.png" alt="Soil profiles in EnMAP-Box" width="300">                                |
| [Water](examples/water/)         | <img src="examples/water/.assets/img_speclib_enmapbox.png" alt="Water spectral profiles in EnMAP-Box" width="300">                     |

## How to download this repository

The Grassland and Savanna examples use [Git Large File Storage (Git LFS)](https://git-lfs.com/)
for their UAV orthophotos. Install [Git](https://git-scm.com/downloads) and Git LFS, then run
these commands in a terminal to download the repository and all LFS files for the current branch.

```bash
git lfs install
git clone https://github.com/EnMAP-Box/spectral-library-examples.git
cd spectral-library-examples
git lfs pull
```

If you already cloned the repository, open a terminal in the repository folder and run
`git lfs install` followed by `git lfs pull`.

Run `git lfs ls-files` to verify the download. Each file should have a `*` after its ID.
A `-` means the file is still an LFS pointer.
