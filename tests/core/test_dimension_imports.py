import unittest

from dekespo_ai_sdk.core import dim2d, dim3d, dimensions


class DimensionImports(unittest.TestCase):
    def test_existing_imports_refer_to_the_same_classes(self):
        self.assertIs(dimensions.Dim2D, dim2d.Dim2D)
        self.assertIs(dimensions.Dim3D, dim3d.Dim3D)
