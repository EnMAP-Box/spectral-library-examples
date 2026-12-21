"""Start EnMAP-Box from the enmapbox QGIS user profile."""

import os
from pathlib import Path

from qgis.core import QgsApplication

input_profiles = Path(__file__).parent / 'input/EnMAP_Speclib'
output_speclib = Path(__file__).parent / 'output/geology_speclib.geojson'

app = QgsApplication.instance()

if not app:
    # this is only required if you want to run the
    # script from outside a QGIS Desktop Python console
    qgis_profile_dir = Path.home() / '.local/share/QGIS/QGIS4/profiles/enmapbox'
    if not qgis_profile_dir.is_dir():
        raise FileNotFoundError(f'QGIS user profile directory not found: {qgis_profile_dir}')
    from qgis.core import QgsUserProfile

    # initialize QGIS
    QgsUserProfile(str(qgis_profile_dir)).initSettings()
    app = QgsApplication([], True, str(qgis_profile_dir), "desktop")
    app.initQgis()
    from processing.core.Processing import Processing

    Processing.initialize()

    # # make the EnMAP-Box code available to Python and initialize it
    import sys

    sys.path.append(str(qgis_profile_dir / 'python/plugins/enmapboxplugin'))
    import enmapbox

    enmapbox.initAll()

# set the parameters for the enmapbox:importspectralprofiles algorithm
parameters = {
    'INPUT': str(input_profiles),
    'TYPE': 'ENVI',
    'OUTPUT': str(output_speclib)
}
os.makedirs(output_speclib.parent, exist_ok=True)
import qgis.processing

qgis.processing.run('enmapbox:importspectralprofiles', parameters)
