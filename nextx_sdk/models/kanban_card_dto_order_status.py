from typing import Literal

KanbanCardDtoOrderStatus = Literal['CANCELLED', 'CLOSED', 'DRAFT', 'IN_PROGRESS', 'RELEASED', 'TO_CLOSE']

KANBAN_CARD_DTO_ORDER_STATUS_VALUES: set[KanbanCardDtoOrderStatus] = { 'CANCELLED', 'CLOSED', 'DRAFT', 'IN_PROGRESS', 'RELEASED', 'TO_CLOSE',  }

def check_kanban_card_dto_order_status(value: str) -> KanbanCardDtoOrderStatus:
    if value in KANBAN_CARD_DTO_ORDER_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {KANBAN_CARD_DTO_ORDER_STATUS_VALUES!r}")
