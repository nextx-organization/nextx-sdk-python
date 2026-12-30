from typing import Literal

QualityCertificatesListStatus = Literal['CANCELLED', 'ISSUED']

QUALITY_CERTIFICATES_LIST_STATUS_VALUES: set[QualityCertificatesListStatus] = { 'CANCELLED', 'ISSUED',  }

def check_quality_certificates_list_status(value: str) -> QualityCertificatesListStatus:
    if value in QUALITY_CERTIFICATES_LIST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUALITY_CERTIFICATES_LIST_STATUS_VALUES!r}")
