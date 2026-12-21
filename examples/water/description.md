# Example *Water*

The data in [`input/spectrallibrary_AWI.xlsx`](input/spectrallibrary_AWI.xlsx) and [`input/all.Rrs`](input/all.Rrs)
was kindly provided
by [Dr. Marianna Altenburg Soppa](https://www.awi.de/en/about-us/organisation/staff/single-view/mariana-altenburg-soppa.html)
from Alfred-Wegener-Institute (AWI). It contains water spectra from different sources, e.g. Lake Constance, the North
Sea, the Bornean coast, and the Peruvian coast.

The spectral profiles in the Excel workbook (*.xlsx) are stored in different ways: In the “Benchmark dataset” sheet, the
values of a single spectral profile are located in the same column, whereas on the "GLORIA" sheet, they are located in
the same row. The "read_me" page contains additional information.

## How to import the spectral profiles into the EnMAP-Box

### A: Convert the Excel workbook data into a CSV file with consistent format

The EnMAP-Box can import spectral profiles from CSV files that are formatted similar like CSV file downloads from the
[Ecological Spectral Information System (EcoSIS)](https://www.ecosis.org/). Such CSV file should have the following
structure:

* 1st row contains the attribute names
    * from left to right: columns with normal attribute names
    * followed by columns with the wavelength, e.g, `350` for values measured at 350 nm
* each following row describes a single spectral profile, starting with attribute values like *Site_name*,*DateTime
  UTC*, etc., and finally a reflectance value for each wavelength column.

For example:

````csv
Site_name, ... , Latitude, Longitude, ..., 350, 351, ..., 2500
Lake Constance, ..., 47.6343166666667,9.3692, .., 0.01, 0.03, ..., 0.45
````

To create such a table:

1. Open the [spectrallibrary_AWI.xlsx](input/spectrallibrary_AWI.xlsx) workbook in a spreadsheet editor (LibreOffice,
   Excel, ...).
2. Create a new window with an empty spreadsheet, e.g. `input/water_profiles.ods` where you can copy & paste data from
   spectrallibrary_AWI.xlsx to
3. Copy the "read_me" table into the new spreadsheet.
4. Append the "GLORIA dataset" to the new spreadsheet table.
    * Ensure that pasted lines match on the `GLORIA_ID` column values.
    * Move the pasted wavelength values (*Rrs_350*, *Rrs_351*, ...) to the top row and
      remove the *Rrs_* prefix
    * Ensure that Longitude and Latitude values are recognized as numbers, not text (i.e. `47.634` instead `47,634`)

5. The profile values in the "Benchmark dataset" needs to be transposed.
   Take care that the GLORIA data starts with 350 nm, but the benchmark at 380 nm!
    * select the column values of the "MEAN_Rs" column
    * paste them transposed into the Lake Constance line and column related to 380 nm of the new spreadsheet table

6. Finally, ensure each data cell is assigned to the correct data format:
    * for cells with numeric values, e.g. *Latitude*, *Longitude* and all cells that
      contain wavelength values, set the cell format to Decimal
    * ensure that text cells are assigned to text format

7. Save / export the new spreadsheet as CSV file, e.g. `input/water_profiles.csv`
    * use UTF-8 encoding
    * use comma (',') as field delimiter
    * ensure that numeric values are not wrapped or pre-pended by any quotation marks.
      For example `"0.815"` or `` `0.815 `` will be read as text, `0.815` as a number.

Now you can use the `enmapbox:importspectralprofiles` algorithm to import the data into a vector layer:

* from a command line (CLI):
  ````bash
  qgis_process --profile enmapbox \
    enmapbox:importspectralprofiles \
    INPUT=input/water_profiles.csv \
    OUTPUT=output/water_speclib.gpkg
  ```

* from Python: (tbd.):
  ````python
  # tbd.
  ````

* from the QGIS/EnMAP-Box graphical user interface:

  ![Screenshot import spectral profiles in QGIS GUI](.assets/img_import_qgis.png)

The imported spectral library can be opened in QGIS to visualize the measurement location
and spectral profiles:
![The imported spectral library in QGIS](.assets/img_speclib_qgis.png)

With the spectral viewer of the EnMAP-Box, we can compare the profiles:

![The imported spectral library in EnMAP-Box](.assets/img_speclib_enmapbox.png)
