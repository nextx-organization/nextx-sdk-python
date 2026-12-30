from typing import Literal

UpdateBomRequestType = Literal['KIT', 'MANUFACTURE', 'SUBCONTRACT']

UPDATE_BOM_REQUEST_TYPE_VALUES: set[UpdateBomRequestType] = { 'KIT', 'MANUFACTURE', 'SUBCONTRACT',  }

def check_update_bom_request_type(value: str) -> UpdateBomRequestType:
    if value in UPDATE_BOM_REQUEST_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_BOM_REQUEST_TYPE_VALUES!r}")
