import pytest
from napalm.base.exceptions import ModuleImportError

from nornir_napalm.plugins.connections import Napalm


class Test:
    def test_open_without_platform_raises(self):
        with pytest.raises(ModuleImportError, match="platform"):
            Napalm().open(hostname="dev1", username=None, password=None, port=None, platform=None)
