from datalab_app_plugin_refine import __version__
from datalab_app_plugin_refine.blocks import XRDRefinementBlock


def test_version():
    assert __version__


def test_xrd_refinement_block():
    block = XRDRefinementBlock
    assert block.version == __version__
    assert block.blocktype == "xrd_refinement"
    assert block.accepted_file_extensions == (".zip",)
