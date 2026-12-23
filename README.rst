.. image:: https://img.shields.io/badge/docs-passing-green.svg
   :target: https://nornir.tech/nornir_napalm/
   :alt: Documentation

.. image:: https://github.com/nornir-automation/nornir_napalm/workflows/test_nornir_napalm/badge.svg
   :target: https://github.com/nornir-automation/nornir_napalm/actions?query=workflow%3Atest_nornir_napalm
   :alt: test_nornir_napalm

nornir_napalm
=============

Collection of simple plugins for `nornir <https://github.com/nornir-automation/nornir/>`_

Installation
------------

Version 0.7.0 supports Python 3.10 through 3.15 and requires Nornir 3.7.0 or later
in the 3.x series. This is the last release to support Python 3.10.

.. code::

    pip install nornir_napalm

Documentation
-------------

You can access the plugin documentation at `https://nornir.tech/nornir_napalm <https://nornir.tech/nornir_napalm>`_

Plugins
-------

Connections
___________

* **napalm** - Connect to network devices using `napalm <https://github.com/napalm-automation/napalm/>`_

Tasks
_____

* **napalm_cli** - Call napalm's `cli` method
* **napalm_configure** - Call napalm's `configure` method. It also allows committing/discarding configurations.
* **napalm_get** - Call napalm's `get_*` methods
* **napalm_ping** - Call napalm's `ping` method`
* **napalm_validate** - Call napalm's `validate` method
