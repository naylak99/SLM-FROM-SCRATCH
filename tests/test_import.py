def test_import():
    import importlib
    m = importlib.import_module("slm_from_scratch")
    assert m is not None
