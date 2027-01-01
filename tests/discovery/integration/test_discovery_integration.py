"""

Tests for Discovery Integration.

"""



from src.discovery.connection.connection_manager import (

    ConnectionManager,

)

from src.discovery.engine.discovery_engine import (

    DiscoveryEngine,

)

from src.discovery.health.health_monitor import (

    HealthMonitor,

)

from src.discovery.integration.discovery_integration import (

    DiscoveryIntegration,

)

from src.discovery.loader.driver_loader import (

    DriverLoader,

)

from src.discovery.registry.device_registry import (

    DeviceRegistry,

)

from src.discovery.resolver.driver_resolver import (

    DriverResolver,

)

from src.discovery.scheduler.discovery_scheduler import (

    DiscoveryScheduler,

)

from src.discovery.scanner.network_scanner import (

    NetworkScanner,

)





def test_default_values() -> None:

    """

    Deve criar a integração com os valores padrão.

    """



    integration = DiscoveryIntegration()



    assert integration.engine is None

    assert integration.scanner is None

    assert integration.registry is None

    assert integration.resolver is None

    assert integration.loader is None

    assert integration.connection_manager is None

    assert integration.health_monitor is None

    assert integration.scheduler is None

    assert integration.integrated is False





def test_components_assignment() -> None:

    """

    Deve armazenar corretamente os componentes informados.

    """



    engine = DiscoveryEngine()

    scanner = NetworkScanner()

    registry = DeviceRegistry()

    resolver = DriverResolver()

    loader = DriverLoader()

    connection_manager = ConnectionManager()

    health_monitor = HealthMonitor()

    scheduler = DiscoveryScheduler()



    integration = DiscoveryIntegration(

        engine=engine,

        scanner=scanner,

        registry=registry,

        resolver=resolver,

        loader=loader,

        connection_manager=connection_manager,

        health_monitor=health_monitor,

        scheduler=scheduler,

    )



    assert integration.engine is engine

    assert integration.scanner is scanner

    assert integration.registry is registry

    assert integration.resolver is resolver

    assert integration.loader is loader

    assert integration.connection_manager is connection_manager

    assert integration.health_monitor is health_monitor

    assert integration.scheduler is scheduler





def test_integrate_returns_false() -> None:

    """

    Deve retornar False na implementação inicial.

    """



    integration = DiscoveryIntegration()



    assert integration.integrate() is False

    assert integration.integrated is False





def test_is_integrated_false() -> None:

    """

    Deve indicar que a integração ainda não foi concluída.

    """



    integration = DiscoveryIntegration()



    assert integration.is_integrated() is False





def test_reset() -> None:

    """

    Deve restaurar o estado inicial da integração.

    """



    integration = DiscoveryIntegration()

    integration.integrated = True



    integration.reset()



    assert integration.integrated is False





def test_repr() -> None:

    """

    Deve retornar uma representação textual da integração.

    """



    integration = DiscoveryIntegration()



    assert repr(integration) == (

        "DiscoveryIntegration("

        "integrated=False)"

    )


