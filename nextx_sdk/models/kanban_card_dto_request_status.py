from typing import Literal

KanbanCardDtoRequestStatus = Literal['APPROVED', 'CANCELLED', 'NEW', 'ORDERED', 'RECEIVED', 'REJECTED', 'SUBMITTED']

KANBAN_CARD_DTO_REQUEST_STATUS_VALUES: set[KanbanCardDtoRequestStatus] = { 'APPROVED', 'CANCELLED', 'NEW', 'ORDERED', 'RECEIVED', 'REJECTED', 'SUBMITTED',  }

def check_kanban_card_dto_request_status(value: str) -> KanbanCardDtoRequestStatus:
    if value in KANBAN_CARD_DTO_REQUEST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {KANBAN_CARD_DTO_REQUEST_STATUS_VALUES!r}")
