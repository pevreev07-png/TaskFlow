def test_dummy():
    assert True

def test_app_import():
    from app import app
    assert app is not None
