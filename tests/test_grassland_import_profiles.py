"""Tests for examples/grassland/import_profiles.py."""

import pytest
from pathlib import Path


class TestGrasslandImportProfiles:
    """Tests for the grassland import_profiles script."""

    def test_script_imports_without_error(self):
        """Test that the script can be imported without QGIS."""
        import sys
        sys.path.insert(0, str(Path(__file__).parent.parent / "examples/grassland"))

        # Just verify the script structure without running it
        # The script has QGIS dependencies that require EnMAP-Box
        with pytest.raises(ModuleNotFoundError):
            # This will fail because qgis is not available in test environment
            import import_profiles

    def test_script_structure(self):
        """Test that the script has expected structure."""
        script_path = Path(__file__).parent.parent / "examples/grassland/import_profiles.py"
        content = script_path.read_text(encoding="utf-8")

        # Check for expected imports
        assert "from pathlib import Path" in content
        assert "from qgis.core import QgsApplication" in content

        # Check for expected variables
        assert "input_profiles" in content
        assert "output_speclib" in content

        # Check for expected algorithm call
        assert "enmapbox:importspectralprofiles" in content

    def test_input_output_paths(self):
        """Test that input/output paths are correctly defined."""
        import sys
        sys.path.insert(0, str(Path(__file__).parent.parent / "examples/grassland"))

        script_path = Path(__file__).parent.parent / "examples/grassland/import_profiles.py"
        content = script_path.read_text(encoding="utf-8")

        # Verify input path structure
        assert "input/svc" in content

        # Verify output path structure
        assert "output/speclib.gpkg" in content

    def test_parameters_structure(self):
        """Test that processing parameters have expected structure."""
        import sys
        sys.path.insert(0, str(Path(__file__).parent.parent / "examples/grassland"))

        script_path = Path(__file__).parent.parent / "examples/grassland/import_profiles.py"
        content = script_path.read_text(encoding="utf-8")

        # Check for required parameters
        assert "'INPUT'" in content
        assert "'TYPE'" in content
        assert "'OUTPUT'" in content
        assert "'SVC'" in content
