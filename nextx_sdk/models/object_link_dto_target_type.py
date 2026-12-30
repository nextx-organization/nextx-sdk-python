from typing import Literal

ObjectLinkDtoTargetType = Literal['call.record', 'crm.contact', 'crm.deal', 'crm.ticket', 'gym.member', 'hrm.employee', 'office.task', 'sales.order']

OBJECT_LINK_DTO_TARGET_TYPE_VALUES: set[ObjectLinkDtoTargetType] = { 'call.record', 'crm.contact', 'crm.deal', 'crm.ticket', 'gym.member', 'hrm.employee', 'office.task', 'sales.order',  }

def check_object_link_dto_target_type(value: str) -> ObjectLinkDtoTargetType:
    if value in OBJECT_LINK_DTO_TARGET_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OBJECT_LINK_DTO_TARGET_TYPE_VALUES!r}")
