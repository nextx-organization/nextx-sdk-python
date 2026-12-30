from typing import Literal

OperationSpecKind = Literal['INTERNAL', 'SUBCONTRACT']

OPERATION_SPEC_KIND_VALUES: set[OperationSpecKind] = { 'INTERNAL', 'SUBCONTRACT',  }

def check_operation_spec_kind(value: str) -> OperationSpecKind:
    if value in OPERATION_SPEC_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPERATION_SPEC_KIND_VALUES!r}")
