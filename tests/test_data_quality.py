from pathlib import Path
import unittest
import pandas as pd
import tempfile

from src.collect_data import inspect_dataset


# Locate project folder
PROJECT_FOLDER = Path(__file__).resolve().parents[1]
PROCESSED_FOLDER = PROJECT_FOLDER / "data" / "processed"

DATASETS = [
    "cleaned_local_rice.csv",
    "cleaned_white_beans.csv",
    "cleaned_garri.csv"
]


class TestDataQuality(unittest.TestCase):

    def test_all_datasets_exist(self):
        for filename in DATASETS:
            file_path = PROCESSED_FOLDER / filename
            self.assertTrue(file_path.exists())

    def test_required_columns_exist(self):
        for filename in DATASETS:
            data = pd.read_csv(PROCESSED_FOLDER / filename)

            required_columns = [
                "id", "submission", "date",
                "statelabel", "price", "commodity"
            ]

            for column in required_columns:
                self.assertIn(column, data.columns)

    def test_prices_are_positive(self):
        for filename in DATASETS:
            data = pd.read_csv(PROCESSED_FOLDER / filename)
            self.assertTrue((data["price"] > 0).all())

    def test_dates_are_valid(self):
        for filename in DATASETS:
            data = pd.read_csv(PROCESSED_FOLDER / filename)

            dates = pd.to_datetime(
                data["date"], errors="coerce"
            )

            self.assertFalse(dates.isna().any())

    def test_expected_states_exist(self):
        for filename in DATASETS:
            data = pd.read_csv(PROCESSED_FOLDER / filename)

            self.assertIn("KANO", data["statelabel"].values)
            self.assertIn("LAGOS", data["statelabel"].values)

    def test_invalid_price_detection(self):
        test_prices = pd.Series([100, 250, -10, 0])
        valid_prices = test_prices[test_prices > 0]

        self.assertEqual(len(valid_prices), 2)

    # ERROR-HANDLING TESTS

    def test_missing_file_detection(self):
        with tempfile.TemporaryDirectory() as temporary_folder:

            missing_file = Path(temporary_folder) / "missing.csv"

            result = inspect_dataset("Test Commodity", missing_file)

            self.assertEqual(result["status"], "Missing file")

    def test_missing_columns_detection(self):
        with tempfile.TemporaryDirectory() as temporary_folder:

            test_file = Path(temporary_folder) / "test.csv"

            test_data = pd.DataFrame({
                "date": ["12/03/2024"],
                "price": [500]
            })

            test_data.to_csv(test_file, index=False)

            result = inspect_dataset("Test Commodity", test_file)

            self.assertEqual(
                result["status"],
                "Missing required columns"
            )

    def test_invalid_dates_and_prices_detection(self):
        with tempfile.TemporaryDirectory() as temporary_folder:

            test_file = Path(temporary_folder) / "test.csv"

            test_data = pd.DataFrame({
                "date": ["invalid-date", "12/03/2024"],
                "statelabel": ["KANO", "LAGOS"],
                "commodity": ["Test", "Test"],
                "price": ["invalid-price", "500"]
            })

            test_data.to_csv(test_file, index=False)

            result = inspect_dataset("Test Commodity", test_file)

            self.assertEqual(result["invalid_dates"], 1)
            self.assertEqual(result["invalid_prices"], 1)


if __name__ == "__main__":
    unittest.main()