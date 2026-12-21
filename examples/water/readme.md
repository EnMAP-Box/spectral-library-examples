# Example *Water*

The Excel workbook [`input/spectrallibrary_AWI.xlsx`](input/spectrallibrary_AWI.xlsx)
was kindly provided by [Dr. Marianna Altenburg Soppa](https://www.awi.de/en/about-us/organisation/staff/single-view/mariana-altenburg-soppa.html) from Alfred-Wegener-Institut (AWI). It contains water spectra from different sources, e.g. Lake Constance, the North Sea, the Bornean coast, and the Peruvian coast.

The individual spectral profiles were stored in very different ways:
In the “Benchmark dataset” sheet, the spectral values of a single spectral profile are located in the same column, whereas on the "GLORIA" sheet, they are located in the same row. The "read_me" page contains additional metadata.

The following section demonstrates how the various profiles and their metadata can be uniformly imported into an EnMAP-Box Spectral Library, following the description of the profiles in the “read_me” sheet.


## How to import the spectral profiles into the EnMAP-Box

### A: Convert the Excel workbook data into a CSV file with consistent format

The EnMAP-Box can import spectral profiles from CSV files that are formatted like 
outputs from the EcoSIS library. It should have a structure like

* First row: column headers
  * from left to right
  * followed by the wavelength values, e.g, `350` for values measured at 350 nm
* Each following describes the data for a single spectral profile 

For example:
````csv
name, ... , Latitude, Longitude, ..., 350, 351, ..., 2500
Profile 1, ..., 43.23, 23.23, .., 0.01, 0.03, ..., 0.45
````

To create such a table:

1. Open the [spectrallibrary_AWI.xlsx](input/spectrallibrary_AWI.xlsx) workbook in a spreadsheet editor (LibreOffice, Excel, ...).
2. Create a new window with an empty spreadsheet where you can copy & paste data from spectrallibrary_AWI.xlsx to 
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
   * for cells with numeric values, set the cell format to Decimal, e.g. for 
     *Latitude*, *Longitude* and all cells that contain wavelength values
   * ensure that text cells are assigned to text format
   * ~~Set empty cells in the 2nd line, and hence the fist line with data, to NaN.~~
   
7. Save / export the new spreadsheet as CSV file, e.g. `input/merged_tables.csv`
    * use UTF-8 encoding
    * use comma (',') as field delimiter
    * ensure that numeric values are not wrapped or pre-pended by any quotation marks.
      For example `"0.815"` or `` `0.815 `` will be read as text, `0.815` as a number. 


Now you can use the `enmapbox:importspectralprofiles` algorithm to import the data into a vector layer:

* from a command line (CLI):
  ````bash
  qgis_process --profile enmapbox \
    enmapbox:importspectralprofiles \
    INPUT=input/merged_tables.csv \
    OUTPUT=spectral_library.gpkg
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
