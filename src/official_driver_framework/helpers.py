"""

Helpers utilizados pelos testes do Official Driver Framework.

"""



from __future__ import annotations



from official_driver_framework.official_driver_plugin import (

    OfficialDriverPlugin,

)





def validate_plugin_contract(

    plugin: OfficialDriverPlugin,

    *,

    expected_template: type |None = None,

) -> None:

    """

    Valida o contrato mínimo exigido por um Official Driver Plugin.

    """



    assert isinstance(plugin, OfficialDriverPlugin)



    if expected_template is not None:

        assert isinstance(plugin, expected_template)



    metadata = plugin.metadata



    assert metadata is not None



    assert isinstance(plugin.plugin_id, str)

    assert plugin.plugin_id



    assert isinstance(plugin.plugin_name, str)

    assert plugin.plugin_name



    assert isinstance(plugin.manufacturer, str)

    assert plugin.manufacturer



    assert isinstance(plugin.version, str)

    assert plugin.version



    assert isinstance(plugin.framework_version, str)

    assert plugin.framework_version



    assert isinstance(plugin.contract_version, int)

    assert plugin.contract_version >= 2



    assert isinstance(plugin.supported_families, tuple)

    assert len(plugin.supported_families) > 0



    assert isinstance(plugin.supported_models, tuple)

    assert isinstance(plugin.supported_protocols, tuple)



    assert plugin.loaded is False



    plugin.load()

    assert plugin.loaded is True



    plugin.load()

    assert plugin.loaded is True



    plugin.unload()

    assert plugin.loaded is False



    plugin.unload()

    assert plugin.loaded is False



    text = repr(plugin)



    assert plugin.manufacturer in text

    assert plugin.plugin_name in text

    assert plugin.version in text




