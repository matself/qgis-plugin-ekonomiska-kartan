"""Load the plugin inside a real QGIS (skipped when QGIS is not importable)."""
import sys
from pathlib import Path

import pytest

pytest.importorskip("qgis.core")

from qgis.testing import start_app  # noqa: E402
from qgis.testing.mocked import get_iface  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

start_app()


def test_class_factory_and_lifecycle():
    from ekonomiska_kartan import classFactory

    plugin = classFactory(get_iface())
    plugin.initGui()
    plugin.unload()


def test_grid_layer_for_a_map_without_extent():
    from qgis.core import QgsRectangle

    from ekonomiska_kartan import gridlayer

    layer = gridlayer.update_layer(QgsRectangle())  # empty project: the canvas extent is null
    assert layer.featureCount() == 0
    gridlayer.remove_layer()
