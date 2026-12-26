from importlib.metadata import version

import starlette_admin_beercss


def test_the_version_is_that_of_the_package():
    assert starlette_admin_beercss.__version__ == version("starlette-admin-beercss")
