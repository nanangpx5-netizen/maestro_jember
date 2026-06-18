import os
import tempfile

import pandas as pd
import pytest

from maestro_jember import OUTPUT_DIR


class TestMaestroOutputDir:
    def test_output_dir_constant(self):
        assert OUTPUT_DIR.endswith("MAESTRO_OUTPUT")

    def test_output_dir_is_absolute(self):
        assert os.path.isabs(OUTPUT_DIR)
