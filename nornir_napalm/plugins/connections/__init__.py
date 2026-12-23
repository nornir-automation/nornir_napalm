from typing import Any

from napalm import get_network_driver
from napalm.base.exceptions import ModuleImportError
from nornir.core.configuration import Config

CONNECTION_NAME = "napalm"


class Napalm:
    """
    This plugin connects to the device using the NAPALM driver and sets the
    relevant connection.

    The dictionary passed via ``extras`` is passed directly as kwargs to the
    napalm constructor. This means you could pass the dictionary::

        {"optional_args" :{ "global_delay_factor": 2}}

    To tell napalm to pass that option to netmiko.
    """

    def open(
        self,
        hostname: str | None,
        username: str | None,
        password: str | None,
        port: int | None,
        platform: str | None,
        extras: dict[str, Any] | None = None,
        configuration: Config | None = None,
    ) -> None:
        extras = extras or {}

        parameters: dict[str, Any] = {
            "hostname": hostname,
            "username": username,
            "password": password,
            "optional_args": {},
        }

        try:
            parameters["optional_args"]["ssh_config_file"] = configuration.ssh.config_file  # type: ignore
        except AttributeError:
            pass

        parameters.update(extras)

        if port and "port" not in parameters["optional_args"]:
            parameters["optional_args"]["port"] = port

        if not platform:
            msg = (
                f"No platform set for host {hostname!r}: set `platform` on the host "
                f"or in its `{CONNECTION_NAME}` connection options"
            )
            raise ModuleImportError(msg)

        network_driver = get_network_driver(platform)
        connection = network_driver(**parameters)
        connection.open()
        self.connection = connection

    def close(self) -> None:
        self.connection.close()
