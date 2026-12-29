from typing import Literal

InvoiceDtoAdjustmentType = Literal['ADJUST', 'CANCEL', 'REPLACE']

INVOICE_DTO_ADJUSTMENT_TYPE_VALUES: set[InvoiceDtoAdjustmentType] = { 'ADJUST', 'CANCEL', 'REPLACE',  }

def check_invoice_dto_adjustment_type(value: str) -> InvoiceDtoAdjustmentType:
    if value in INVOICE_DTO_ADJUSTMENT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INVOICE_DTO_ADJUSTMENT_TYPE_VALUES!r}")
