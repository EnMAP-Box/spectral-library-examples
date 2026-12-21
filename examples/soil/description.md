# Example *Soil*

The data in 
[`Chabrillat_GFZ_selectionGermany_Spain_Namibia_4EnMAPBOX.xlsx`](input/Chabrillat_GFZ_selectionGermany_Spain_Namibia_4EnMAPBOX.xlsx)
describes spectral profiles from topsoil, measured for locations in Germany, Spain and Namibia.

The "Planilha1" worksheet contains data for a total of 21 spectral profiles and is structured as followed:

* A18-H40: attributes values for Location, Sample ID, Latitude, Longitude and fractions from clay, sand, silt, and soil organic carbon in %
* I18-CEA40: reflectance values (some rows are empty)
* I17-CEA17: wavelength in nm

In addition, additional measurements exists from profiles measured in Namibia:

* B44-B49: Sample ID (matches those in B18-A40)
* E44-H49: Mineral fractions for quartz, halite, gypsum and calcite

![Chabrillat_GFZ_selectionGermany_Spain_Namibia_4EnMAPBOX.xlsx](.assets/img_excel_tables.png)


## How to import the spectral profiles into EnMAP-Box

### A. Convert the workbook to EcoSIS CSV

An easy way to import such data is to create a CSV file structured like the CSV file you can download from the EcoSIS database ([https://www.ecosis.org/](https://www.ecosis.org/)).
An example is give in [soil_profiles.csv](input/soil_profiles.csv). The CSV consists of:
* one header line only (= first row)
* left columns contain data like the profile id, location names, coordinate and soil properties
* values from a *Latitude* and *Longitude* column will be interpreted as point EPSG:4326 coordinates     
* right column names that start with a number indicate wavelength values. The wavelength unit is assumed to be in nanometers, but can be specified like in *450 nm* or *0.45 μm*
* remove empty lines
* remove "NA" values. Let empty cells be empty

![A cleaned CSV file](.assets/img_cleaned_csv.png)

Now we can import the data into a vector file that shows the sample locations and contains the profiles values:

```bash
qgis_process --profile enmapbox run enmapbox:importspectralprofiles -- \
  INPUT=examples/soil/input/soil_profiles.csv \
  OUTPUT=examples/soil/soil_speclib.gpkg
```

### B. Read the workbook directly and write a GeoPackage

Using the openpyxl the workbook data can be easily read into Python.


Run [`import_profiles.py`](import_profiles.py) with a `.gpkg` output path.
This workflow uses `openpyxl` to read the workbook and GDAL to write the library.
It runs without a CSV intermediate or any QGIS API. 
```bash
python examples/soil/import_profiles.py examples/soil/output/gdal/enmapbox_speclib.gpkg
```


### View the result

tbd.