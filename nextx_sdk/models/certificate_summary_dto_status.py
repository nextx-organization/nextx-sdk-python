from typing import Literal

CertificateSummaryDtoStatus = Literal['CANCELLED', 'ISSUED']

CERTIFICATE_SUMMARY_DTO_STATUS_VALUES: set[CertificateSummaryDtoStatus] = { 'CANCELLED', 'ISSUED',  }

def check_certificate_summary_dto_status(value: str) -> CertificateSummaryDtoStatus:
    if value in CERTIFICATE_SUMMARY_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CERTIFICATE_SUMMARY_DTO_STATUS_VALUES!r}")
