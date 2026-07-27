from dataclasses import dataclass


@dataclass
class HealthStatus:
    application: bool
    directories: bool
    configuration: bool


def get_health_status() -> HealthStatus:
    return HealthStatus(
        application=True,
        directories=True,
        configuration=True,
    )