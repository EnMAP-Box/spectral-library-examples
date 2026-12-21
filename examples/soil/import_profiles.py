"""Export the GFZ soil workbook as EcoSIS CSV or an EnMAP-Box GeoPackage."""

import argparse
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import List

from openpyxl import load_workbook
from openpyxl.utils import get_column_letter, get_column_interval

# 1. read profile data from XLSX
path_workbook = Path(__file__).parent / "input/Chabrillat_GFZ_selectionGermany_Spain_Namibia_4EnMAPBOX.xlsx"

workbook = load_workbook(str(path_workbook), read_only=True, data_only=True)
sheet = workbook["Planilha1"]

# 1.1. read data from the 1st table
attribute_names = [c.value for c in sheet['A16:H16'][0]]
wavelengths = [float(c.value) for c in sheet['I17:CEA17'][0]]

profiles = dict()
for row in range(18, 41):
    attribute_values = [c.value for c in sheet[f'A{row}:H{row}'][0]]
    profile_values = [c.value for c in sheet[f'I{row}:CEA{row}'][0]]
    if profile_values[0] is None:
        # this is an empty line
        continue
    profiles_values = [float(v) for v in profile_values]
    data = dict()
    for a, v in zip(attribute_names, attribute_values):
        data[a] = v
    data['profile'] = {
        'x': wavelengths,
        'y': profile_values,
        'xUnit': 'nm',
    }
    sample_id = data['Sample_ID']

    profiles[sample_id] = data

# 1.2. append data from the 2nd table (Namibia profiles)

for row in range(44,50):
    s = ""


attributes += [c.value for c in sheet['A16:H16'][0]]

def get_row(r: int, c1:str, c2:str) -> List:
    return [
        sheet[f'']
        for c in get_column_interval(c1, c2)
    ]

def get_col(c: str, r1: int, r2: int) -> List:
    return [
        sheet.cell(row=r1, column=c).value
    ]

# read the header A16-H16

attribute_names = get_row(16, 'A', 'H')

s = ""


workbook.close()



SAMPLE_BLOCKS = ((18, 23), (25, 33), (35, 40))
TEXT_FIELDS = ("Location", "Sample_ID", "Notes")
NUMBER_FIELDS = (
    "Latitude", "Longitude", "Clay_pct", "Sand_pct", "Silt_pct",
    "Organic_Carbon_pct", "Quartz_pct", "Halite_pct", "Gypsum_pct",
    "Calcite_pct",
)

PROFILE_STYLE = """<!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'>
<qgis styleCategories="Fields|Forms">
  <fieldConfiguration>
    <field name="reflectance">
      <editWidget type="SpectralProfile"><config><Option/></config></editWidget>
    </field>
  </fieldConfiguration>
</qgis>
"""


def read_workbook(path):
    """Read sample blocks and join Omongwa mineralogy by sample ID."""
    workbook = load_workbook(path, read_only=True, data_only=True)
    try:
        rows = list(workbook["Planilha1"].values)
    finally:
        workbook.close()

    # Read data from cells A11-A15 (rows 11-15, column 0)
    # These rows contain location/note information
    a11_to_a15 = [rows[i][0] if i < len(rows) else None for i in range(10, 15)]

    wavelengths = list(range(350, 2501))
    if list(rows[16][8:]) != wavelengths:
        raise ValueError("Expected wavelengths 350–2500 nm in row 17")

    minerals = {}
    for row in rows[43:49]:
        _, sample_id, _, _, *percentages = row[:8]
        sample_id = str(sample_id)
        if sample_id in minerals:
            raise ValueError(f"Duplicate mineralogy record for {sample_id}")
        minerals[sample_id] = tuple(percentages)

    profiles = []
    for first, last in SAMPLE_BLOCKS:
        location = rows[first - 1][0]
        for row in rows[first - 1:last]:
            label, sample_id, latitude, longitude, *soil = row[:8]
            sample_id = str(sample_id)
            notes = label if label != location else None
            soil = tuple(None if value in ("NA", None) else value for value in soil)
            if location == "Omongwa (Namibia)":
                mineralogy = minerals.pop(sample_id)
            else:
                mineralogy = (None,) * 4
            attributes = (location, sample_id, notes, latitude, longitude, *soil, *mineralogy)
            profiles.append((attributes, [float(value) for value in row[8:]]))

    if minerals:
        raise ValueError(f"Mineralogy records without spectra: {', '.join(minerals)}")
    return wavelengths, profiles


def write_csv(path, wavelengths, profiles):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow((*TEXT_FIELDS, *NUMBER_FIELDS, *wavelengths))
        writer.writerows((*attributes, *values) for attributes, values in profiles)


def write_geopackage(path, wavelengths, profiles):
    from osgeo import gdal, ogr, osr

    gdal.UseExceptions()
    ogr.UseExceptions()
    osr.UseExceptions()
    crs = osr.SpatialReference()
    crs.ImportFromEPSG(4326)

    driver = gdal.GetDriverByName("GPKG")
    with driver.Create(str(path), 0, 0, 0, gdal.GDT_Unknown) as dataset:
        layer = dataset.CreateLayer(path.stem, crs, ogr.wkbPoint)
        for name in TEXT_FIELDS:
            layer.CreateField(ogr.FieldDefn(name, ogr.OFTString))
        for name in NUMBER_FIELDS:
            layer.CreateField(ogr.FieldDefn(name, ogr.OFTReal))
        profile_field = ogr.FieldDefn("reflectance", ogr.OFTString)
        profile_field.SetSubType(ogr.OFSTJSON)
        layer.CreateField(profile_field)

        for attributes, values in profiles:
            feature = ogr.Feature(layer.GetLayerDefn())
            for index, value in enumerate(attributes):
                if value is not None:
                    feature.SetField(index, value)

            latitude, longitude = attributes[3:5]
            point = ogr.Geometry(ogr.wkbPoint)
            point.AddPoint_2D(longitude, latitude)
            feature.SetGeometry(point)

            profile = {"x": wavelengths, "xUnit": "nm", "y": values}
            feature.SetField("reflectance", json.dumps(profile, allow_nan=False))
            layer.CreateFeature(feature)

    # QGIS loads the default style from a sidecar with the same base name.
    path.with_suffix(".qml").write_text(PROFILE_STYLE, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Output .csv or .gpkg path")
    args = parser.parse_args()
    output = args.output
    writers = {".csv": write_csv, ".gpkg": write_geopackage}
    if output.suffix not in writers:
        parser.error("output must end in .csv or .gpkg")

    outputs = [output]
    if output.suffix == ".gpkg":
        outputs.append(output.with_suffix(".qml"))
    for path in outputs:
        if path.exists():
            parser.error(f"output already exists: {path}")

    wavelengths, profiles = read_workbook(WORKBOOK)
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temp:
        writers[output.suffix](Path(temp) / output.name, wavelengths, profiles)
        for path in outputs:
            (Path(temp) / path.name).rename(path)

    print(f"Wrote {len(profiles)} profiles with {len(wavelengths)} bands to {output}")


if __name__ == "__main__":
    main()
