import unittest
from datetime import datetime
from importlib.util import find_spec
from unittest.mock import patch

from ludos.rechunk.model import MetaPackage


class RechunkUtilsTests(unittest.TestCase):
    @unittest.skipUnless(find_spec("numpy"), "requires ludos[images]")
    def test_update_matrix_wraps_from_iso_week_53_to_week_1(self) -> None:
        from ludos.rechunk.utils import get_update_matrix

        updates = (datetime(2026, 12, 28), datetime(2026, 12, 31), datetime(2027, 1, 4))
        package = MetaPackage(0, "example", (), 1, updates)
        with patch("ludos.rechunk.utils.datetime") as clock:
            clock.now.return_value = datetime(2027, 1, 5)
            for biweekly, columns in [(False, [0, 52]), (True, [0, 104, 105])]:
                with self.subTest(biweekly=biweekly):
                    matrix = get_update_matrix([package], biweekly)
                    self.assertEqual(matrix[0].nonzero()[0].tolist(), columns)


if __name__ == "__main__":
    unittest.main()
