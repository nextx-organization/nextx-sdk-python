from typing import Literal

OutletDetailDtoOutletStatus = Literal['Active', 'Closed', 'Prospect', 'TempClosed']

OUTLET_DETAIL_DTO_OUTLET_STATUS_VALUES: set[OutletDetailDtoOutletStatus] = { 'Active', 'Closed', 'Prospect', 'TempClosed',  }

def check_outlet_detail_dto_outlet_status(value: str) -> OutletDetailDtoOutletStatus:
    if value in OUTLET_DETAIL_DTO_OUTLET_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OUTLET_DETAIL_DTO_OUTLET_STATUS_VALUES!r}")
