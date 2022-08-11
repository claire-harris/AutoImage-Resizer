from types import SimpleNamespace

from lumen_resize import helpers


def test_build_output_path_appends_suffix():
    original = "/tmp/banner.png"
    out = helpers.build_output_path(original, "_check")
    assert out.endswith("_check.png")


def test_choose_target_size_preserves_input():
    width, height = helpers.choose_target_size("image.jpg", 1200, 768)
    assert (width, height) == (1200, 768)


def test_apply_config_sets_defaults():
    args = SimpleNamespace(width=0, height=0, suffix="", watermark="")
    helpers.apply_config(args, {"defaults": {"width": 1980, "suffix": "_test"}})
    assert args.width == 1980
    assert args.suffix == "_test"
    assert args.watermark == ""
