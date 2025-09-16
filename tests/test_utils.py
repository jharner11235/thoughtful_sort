import pytest
from utils import sort


class TestSortFunction:
    # ---- Validation tests ----
    def test_invalid_dimensions_or_mass(self):
        with pytest.raises(ValueError):
            sort(0, 10, 10, 10)
        with pytest.raises(ValueError):
            sort(10, -1, 10, 10)
        with pytest.raises(ValueError):
            sort(10, 10, 10, 0)
        with pytest.raises(ValueError):
            sort(-5, -5, -5, -5)

    # ---- Standard classification ----
    def test_standard_small_package(self):
        assert sort(1, 1, 1, 1) == "STANDARD"

    def test_standard_edge_case(self):
        # Just below heavy thresholds
        assert sort(1, 1, 1, 19.9) == "STANDARD"
        # Volume just below threshold
        assert sort(100, 100, 99.999, 10) == "STANDARD"

    # ---- Special classification ----
    def test_special_due_to_bulkiness_dimension(self):
        assert sort(150, 10, 10, 10) == "SPECIAL"
        assert sort(10, 150, 10, 10) == "SPECIAL"
        assert sort(10, 10, 150, 10) == "SPECIAL"

    def test_special_due_to_bulkiness_volume(self):
        # Exactly at the volume threshold
        assert sort(100, 100, 100, 10) == "SPECIAL"

    def test_special_due_to_mass(self):
        assert sort(10, 10, 10, 20) == "SPECIAL"

    # ---- Rejected classification ----
    def test_rejected_bulk_and_heavy(self):
        assert sort(150, 10, 10, 20) == "REJECTED"
        assert sort(200, 200, 200, 25) == "REJECTED"

    def test_rejected_volume_and_heavy(self):
        # Volume exceeds threshold and mass exceeds threshold
        assert sort(100, 100, 200, 21) == "REJECTED"

    # ---- Edge threshold cases ----
    def test_exact_thresholds(self):
        # Bulky dimension threshold
        assert sort(150, 1, 1, 1) == "SPECIAL"
        # Heavy threshold
        assert sort(1, 1, 1, 20) == "SPECIAL"
        # Both thresholds
        assert sort(150, 1, 1, 20) == "REJECTED"
