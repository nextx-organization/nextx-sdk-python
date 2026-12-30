from typing import Literal

CreateBomRequestType = Literal['KIT', 'MANUFACTURE', 'SUBCONTRACT']

CREATE_BOM_REQUEST_TYPE_VALUES: set[CreateBomRequestType] = { 'KIT', 'MANUFACTURE', 'SUBCONTRACT',  }

def check_create_bom_request_type(value: str) -> CreateBomRequestType:
    if value in CREATE_BOM_REQUEST_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_BOM_REQUEST_TYPE_VALUES!r}")
