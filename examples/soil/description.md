# Example *Soil*

The [soil workbook](input/Chabrillat_GFZ_selectionGermany_Spain_Namibia_4EnMAPBOX.xlsx) contains
21 topsoil reflectance profiles from Germany, Spain and Namibia. The `Planilha1` worksheet has two tables.

| Cells       | Contents                                                                      |
|-------------|-------------------------------------------------------------------------------|
| `A16:H16`   | Location, sample ID, latitude, longitude, clay, sand, silt and organic carbon |
| `A18:H40`   | Sample attributes, with soil fractions in percent                             |
| `I17:CEA17` | 2,151 wavelengths from 350 to 2500 nm in 1 nm steps                           |
| `I18:CEA40` | Reflectance values for each sample                                            |
| `B44:B49`   | Six Namibian sample IDs matching IDs in `B18:B40`                             |
| `E44:H49`   | Quartz, halite, gypsum and calcite percentages, with headers in `E42:H42`     |

![The two tables in the soil workbook](.assets/img_excel_tables.png)

## Import the workbook into EnMAP-Box

Since the workbook is structured in a highly customized way,
its data must first be converted into a standardized format that
can be read by the EnMAP Box.

### A. Manually create a CSV

An easy way to import such data is to create a CSV file structured like the CSV file you can download from the EcoSIS
database ([https://www.ecosis.org/](https://www.ecosis.org/)).
An example is give in [soil_profiles.csv](input/soil_profiles.csv). The CSV consists of:

* one header line only (= first row)
* left columns contain data like the profile id, location names, coordinate and soil properties
* values from a *Latitude* and *Longitude* column will be interpreted as point EPSG:4326 coordinates
* right column names that start with a number indicate wavelength values. The wavelength unit is assumed to be in
  nanometers, but can be specified like in *450 nm* or *0.45 μm*
* remove empty lines
* remove "NA" values. Let empty cells be empty

![A cleaned CSV file](.assets/img_cleaned_csv.png)

Now we can import the data into a vector file that shows the sample locations and contains the profiles values. Assuming
that the EnMAP-Box was installed into the QGIS user profile *enmapbox*, we can use the `enmapbox:importspectralprofiles`
algorithm as following:

```bash
mkdir -p output
qgis_process --profile enmapbox run enmapbox:importspectralprofiles -- \
  INPUT=input/soil_profiles.csv \
  OUTPUT=output/soil_speclib.geojson
```

Open `output/soil_speclib.geojson` in QGIS or EnMAP-Box to view 21 sample locations and spectra.

## B: Read the workbook with Python

[import_profiles.py](import_profiles.py) uses [openpyxl](https://openpyxl.readthedocs.io) to read both tables
and [GDAL](https://gdal.org) to write a separate GeoJSON at `output/soil_speclib_gdal.geojson`.

The created vector layer can be opened in QGIS / EnMAP-Box to show the imported profiles, their attributes and map
locations.

![The imported profiles with the EnMAP-Box](.assets/img_outputs_enmapbox.png)
