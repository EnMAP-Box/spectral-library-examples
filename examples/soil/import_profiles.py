"""
Export the spectral profiles from Chabrillat_GFZ_selectionGermany_Spain_Namibia_4EnMAPBOX.xlsx into
a vector layer that can be displayed in QGIS / EnMAP-Box.
"""
import json
import os
from pathlib import Path

from openpyxl import load_workbook
from osgeo import gdal, ogr, osr

gdal.UseExceptions()

path_workbook = Path(__file__).parent / "input/Chabrillat_GFZ_selectionGermany_Spain_Namibia_4EnMAPBOX.xlsx"
path_speclib = Path(__file__).parent / "output/soil_speclib_gdal.geojson"

# 1. read profile data from XLSX workbook
workbook = load_workbook(str(path_workbook), read_only=True, data_only=True)
sheet = workbook["Planilha1"]

# 1.1. read data from the 1st table
attribute_names = [str(c.value).strip().removesuffix('.')
                   for c in sheet['A16:H16'][0]
                   ]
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
        if v in [None, 'NA']:
            continue
        if isinstance(v, str):
            v = v.strip()
        elif isinstance(v, (int, float)):
            v = float(v)
        data[a] = v
    data['profile'] = {
        'x': wavelengths,
        'y': profile_values,
        'xUnit': 'nm',
    }
    sample_id = data['Sample_ID']

    profiles[sample_id] = data

# 1.2. append data from the 2nd table (Namibia profiles)
additional_attributes = [str(c.value).strip() for c in sheet['E42:H42'][0]]
for row in range(44, 50):
    sample_id = sheet[f'B{row}'].value
    if sample_id not in profiles:
        raise Exception(f"Sample ID {sample_id} not found in profiles")
    attribute_values = [float(c.value) for c in sheet[f'E{row}:H{row}'][0]]
    namibia_data = dict()
    for a, v in zip(additional_attributes, attribute_values):
        namibia_data[a] = v
    profiles[sample_id].update(namibia_data)

attribute_names += additional_attributes
workbook.close()

# 2. write a new spectral library
crs = osr.SpatialReference()
crs.ImportFromEPSG(4326)
os.makedirs(path_speclib.parent, exist_ok=True)

driver = gdal.GetDriverByName("GeoJSON")
with driver.CreateDataSource(str(path_speclib)) as ds:
    layer = ds.CreateLayer(path_speclib.stem, crs, ogr.wkbPoint)

    # create for each attribute a field
    for name in attribute_names:
        for values in profiles.values():
            if name not in values:
                continue
            example_value = values[name]

            if isinstance(example_value, float):
                field = ogr.FieldDefn(name, ogr.OFTReal)
            elif isinstance(example_value, int):
                field = ogr.FieldDefn(name, ogr.OFTInteger)
            else:
                field = ogr.FieldDefn(name, ogr.OFTString)
            layer.CreateField(field)
            break

    profile_field = ogr.FieldDefn("profile", ogr.OFTString)
    profile_field.SetSubType(ogr.OFSTJSON)
    layer.CreateField(profile_field)

    # create new features
    for sample_id, profile in profiles.items():
        feature = ogr.Feature(layer.GetLayerDefn())

        # add the coordinates as geometry
        point = ogr.Geometry(ogr.wkbPoint)
        point.AddPoint_2D(profile['Long'], profile['Lat'])
        feature.SetGeometry(point)

        # add the attributes
        for name in attribute_names:
            if name in profile:
                feature.SetField(name, profile[name])

        # add the spectral profiles
        feature.SetField("profile", json.dumps(profile["profile"]))
        layer.CreateFeature(feature)
        feature.Destroy()

# finally, the QGIS know to interprete the data in profile as spectral profiles.
PROFILE_STYLE = """<!DOCTYPE qgis PUBLIC 'http://mrcc.com/qgis.dtd' 'SYSTEM'>
<qgis styleCategories="Fields|Forms">
  <fieldConfiguration>
    <field name="profile">
      <editWidget type="SpectralProfile"><config><Option/></config></editWidget>
    </field>
  </fieldConfiguration>
</qgis>
"""

path_speclib.with_suffix(".qml").write_text(PROFILE_STYLE, encoding="utf-8")
