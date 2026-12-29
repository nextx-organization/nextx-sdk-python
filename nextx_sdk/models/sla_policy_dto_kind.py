from typing import Literal

SlaPolicyDtoKind = Literal['Comment', 'Message']

SLA_POLICY_DTO_KIND_VALUES: set[SlaPolicyDtoKind] = { 'Comment', 'Message',  }

def check_sla_policy_dto_kind(value: str) -> SlaPolicyDtoKind:
    if value in SLA_POLICY_DTO_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SLA_POLICY_DTO_KIND_VALUES!r}")
