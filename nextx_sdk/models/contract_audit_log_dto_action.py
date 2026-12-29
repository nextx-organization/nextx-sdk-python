from typing import Literal

ContractAuditLogDtoAction = Literal['CANCELLED', 'CREATED', 'DOWNLOADED', 'EMAIL_SENT', 'EXPIRED', 'FINALIZED', 'OTP_FAILED', 'OTP_LOCKED', 'OTP_SENT', 'REJECTED', 'REMINDED', 'SENT', 'SIGNED', 'TEMPLATE_MERGED', 'VIEWED']

CONTRACT_AUDIT_LOG_DTO_ACTION_VALUES: set[ContractAuditLogDtoAction] = { 'CANCELLED', 'CREATED', 'DOWNLOADED', 'EMAIL_SENT', 'EXPIRED', 'FINALIZED', 'OTP_FAILED', 'OTP_LOCKED', 'OTP_SENT', 'REJECTED', 'REMINDED', 'SENT', 'SIGNED', 'TEMPLATE_MERGED', 'VIEWED',  }

def check_contract_audit_log_dto_action(value: str) -> ContractAuditLogDtoAction:
    if value in CONTRACT_AUDIT_LOG_DTO_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTRACT_AUDIT_LOG_DTO_ACTION_VALUES!r}")
