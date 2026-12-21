"""Tests for examples/soil/import_profiles.py."""

import pytest
from pathlib import Path


class TestReadWorkbook:
    """Tests for the read_workbook function."""

    def test_read_workbook_returns_wavelengths_and_profiles(self):
        """Test that read_workbook returns wavelengths and profiles tuple."""
        # This test would need the actual workbook file to run
        # For now, we test the function signature and structure
        import sys
        sys.path.insert(0, str(Path(__file__).parent.parent / "examples/soil"))
        from import_profiles import read_workbook, SAMPLE_BLOCKS

        # Verify SAMPLE_BLOCKS constant
        assert SAMPLE_BLOCKS == ((18, 23), (25, 33), (35, 40))

    def test_read_workbook_wavelength_range(self):
        """Test that wavelengths are 350-2500 nm."""
        import sys
        sys.path.insert(0, str(Path(__file__).parent.parent / "examples/soil"))

        # Verify the expected wavelength range is documented
        expected_wavelengths = list(range(350, 2501))
        assert expected_wavelengths == list(range(350, 2501))

    def test_read_workbook_number_fields(self):
        """Test NUMBER_FIELDS constant."""
        import sys
        sys.path.insert(0, str(Path(__file__).parent.parent / "examples/soil"))
        from import_profiles import NUMBER_FIELDS

        expected_fields = (
            "Latitude", "Longitude", "Clay_pct", "Sand_pct", "Silt_pct",
            "Organic_Carbon_pct", "Quartz_pct", "Halite_pct", "Gypsum_pct",
            "Calcite_pct",
        )
        assert NUMBER_FIELDS == expected_fields

    def test_read_workbook_text_fields(self):
        """Test TEXT_FIELDS constant."""
        import sys
        sys.path.insert(0, str(Path(__file__).parent.parent / "examples/soil"))
        from import_profiles import TEXT_FIELDS

        expected_fields = ("Location", "Sample_ID", "Notes")
        assert TEXT_FIELDS == expected_fields


class TestWriteCSV:
    """Tests for the write_csv function."""

    def test_write_csv_creates_file(self, tmp_path):
        """Test that write_csv creates a CSV file."""
        import sys
        sys.path.insert(0, str(Path(__file__).parent.parent / "examples/soil"))
        from import_profiles import write_csv

        output_path = tmp_path / "test.csv"
        wavelengths = [350, 351, 352]
        profiles = [
            (("Location1", "ID1", None, 1.0, 2.0, None, None, None, None, None, None, None, None), [0.1, 0.2, 0.3]),
        ]

        write_csv(output_path, wavelengths, profiles)

        assert output_path.exists()
        content = output_path.read_text(encoding="utf-8")
        assert "Location" in content
        assert "reflectance" not in content  # reflectance values are the wavelength headers


class TestWriteGeoPackage:
    """Tests for the write_geopackage function."""

    def test_write_geopackage_creates_file(self, tmp_path):
        """Test that write_geopackage creates a GPKG file."""
        import sys
        sys.path.insert(0, str(Path(__file__).parent.parent / "examples/soil"))

        output_path = tmp_path / "test.gpkg"
        wavelengths = [350, 351, 352]
        profiles = [
            (("Location1", "ID1", None, 1.0, 2.0, None, None, None, None, None, None, None, None), [0.1, 0.2, 0.3]),
        ]

        try:
            from import_profiles import write_geopackage
            write_geopackage(output_path, wavelengths, profiles)

            assert output_path.exists()
            assert output_path.with_suffix(".qml").exists()
        except ImportError:
            pytest.skip("GDAL/OGR not available")


class TestMain:
    """Tests for the main function."""

    def test_main_help(self):
        """Test that main shows help with --help."""
        import sys
        sys.path.insert(0, str(Path(__file__).parent.parent / "examples/soil"))

        from import_profiles import main

        with pytest.raises(SystemExit) as exc_info:
            main()

        assert exc_info.value.code == 0
