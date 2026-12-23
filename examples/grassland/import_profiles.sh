#!/usr/bin/env bash
# Run from examples/grassland with EnMAP-Box enabled in this QGIS profile.
set -e
USER_PROFILE="enmapbox"

mkdir -p output
qgis_process --profile "$USER_PROFILE" run enmapbox:importspectralprofiles -- \
  INPUT="$PWD/input/svc" \
  INPUT_TYPE=SVC \
  OUTPUT=output/grassland_speclib.geojson

# Include the optional local orthophoto when available.
layers=(output/grassland_speclib.geojson)
if [[ -f input/uav/odm_orthophoto_subset.tif ]]; then
  layers+=(input/uav/odm_orthophoto_subset.tif)
fi
qgis --profile "$USER_PROFILE" "${layers[@]}"
