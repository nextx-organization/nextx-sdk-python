from typing import Literal

RoutingDtoStatus = Literal['ACTIVE', 'ARCHIVED', 'CONFIGURED', 'DRAFT']

ROUTING_DTO_STATUS_VALUES: set[RoutingDtoStatus] = { 'ACTIVE', 'ARCHIVED', 'CONFIGURED', 'DRAFT',  }

def check_routing_dto_status(value: str) -> RoutingDtoStatus:
    if value in ROUTING_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ROUTING_DTO_STATUS_VALUES!r}")
