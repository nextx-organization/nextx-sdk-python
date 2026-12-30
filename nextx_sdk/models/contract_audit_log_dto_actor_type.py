from typing import Literal

ContractAuditLogDtoActorType = Literal['SIGNER', 'STAFF', 'SYSTEM']

CONTRACT_AUDIT_LOG_DTO_ACTOR_TYPE_VALUES: set[ContractAuditLogDtoActorType] = { 'SIGNER', 'STAFF', 'SYSTEM',  }

def check_contract_audit_log_dto_actor_type(value: str) -> ContractAuditLogDtoActorType:
    if value in CONTRACT_AUDIT_LOG_DTO_ACTOR_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTRACT_AUDIT_LOG_DTO_ACTOR_TYPE_VALUES!r}")
