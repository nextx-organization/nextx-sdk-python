from typing import Literal

PaidNotInvoicedItemDtoStatus = Literal['ADJUSTED', 'ADJUSTED_AT_PROVIDER', 'CANCELLED', 'DELETED_AT_PROVIDER', 'DRAFT', 'ERROR', 'ISSUED', 'MERGED', 'PENDING', 'REPLACED_AT_PROVIDER']

PAID_NOT_INVOICED_ITEM_DTO_STATUS_VALUES: set[PaidNotInvoicedItemDtoStatus] = { 'ADJUSTED', 'ADJUSTED_AT_PROVIDER', 'CANCELLED', 'DELETED_AT_PROVIDER', 'DRAFT', 'ERROR', 'ISSUED', 'MERGED', 'PENDING', 'REPLACED_AT_PROVIDER',  }

def check_paid_not_invoiced_item_dto_status(value: str) -> PaidNotInvoicedItemDtoStatus:
    if value in PAID_NOT_INVOICED_ITEM_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PAID_NOT_INVOICED_ITEM_DTO_STATUS_VALUES!r}")
