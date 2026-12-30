from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.kanban_card_dto_order_status import check_kanban_card_dto_order_status
from ..models.kanban_card_dto_order_status import KanbanCardDtoOrderStatus
from ..models.kanban_card_dto_request_status import check_kanban_card_dto_request_status
from ..models.kanban_card_dto_request_status import KanbanCardDtoRequestStatus
from ..models.kanban_card_dto_state import check_kanban_card_dto_state
from ..models.kanban_card_dto_state import KanbanCardDtoState
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="KanbanCardDto")



@_attrs_define
class KanbanCardDto:
    

    no: int | Unset = UNSET
    """ Số thứ tự thẻ """
    code: None | str | Unset = UNSET
    """ Mã """
    state: KanbanCardDtoState | Unset = UNSET
    """ Tình trạng thẻ: `FULL` còn hàng, `EMPTY` hết hàng, `REPLENISHING` đang bổ sung """
    call_id: None | Unset | UUID = UNSET
    """ Id lần gọi hàng """
    qty: float | Unset = UNSET
    """ Số lượng """
    emptied_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm báo hết hàng """
    started_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm bắt đầu """
    document_id: None | Unset | UUID = UNSET
    """ Id lệnh sản xuất, phiếu chuyển hoặc đề nghị mua đã tạo """
    document_code: None | str | Unset = UNSET
    """ Mã chứng từ đã tạo """
    order_status: KanbanCardDtoOrderStatus | Unset = UNSET
    """ Trạng thái lệnh sản xuất """
    request_status: KanbanCardDtoRequestStatus | Unset = UNSET
    """ Trạng thái đề nghị mua: `NEW`, `SUBMITTED`, `APPROVED`, `REJECTED`, `ORDERED`, `RECEIVED`, `CANCELLED` """
    error: None | str | Unset = UNSET
    """ Nội dung lỗi """
    can_create_again: bool | Unset = UNSET
    """ `true` khi có thể gọi hàng lại vì lệnh cũ đã huỷ hoặc bị từ chối """
    is_late: bool | Unset = UNSET
    """ `true` khi đã trễ hẹn """





    def to_dict(self) -> dict[str, Any]:
        no = self.no

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state


        call_id: None | str | Unset
        if isinstance(self.call_id, Unset):
            call_id = UNSET
        elif isinstance(self.call_id, UUID):
            call_id = str(self.call_id)
        else:
            call_id = self.call_id

        qty = self.qty

        emptied_at: None | str | Unset
        if isinstance(self.emptied_at, Unset):
            emptied_at = UNSET
        elif isinstance(self.emptied_at, datetime.datetime):
            emptied_at = self.emptied_at.isoformat()
        else:
            emptied_at = self.emptied_at

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        elif isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        document_id: None | str | Unset
        if isinstance(self.document_id, Unset):
            document_id = UNSET
        elif isinstance(self.document_id, UUID):
            document_id = str(self.document_id)
        else:
            document_id = self.document_id

        document_code: None | str | Unset
        if isinstance(self.document_code, Unset):
            document_code = UNSET
        else:
            document_code = self.document_code

        order_status: str | Unset = UNSET
        if not isinstance(self.order_status, Unset):
            order_status = self.order_status


        request_status: str | Unset = UNSET
        if not isinstance(self.request_status, Unset):
            request_status = self.request_status


        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        can_create_again = self.can_create_again

        is_late = self.is_late


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if no is not UNSET:
            field_dict["no"] = no
        if code is not UNSET:
            field_dict["code"] = code
        if state is not UNSET:
            field_dict["state"] = state
        if call_id is not UNSET:
            field_dict["callId"] = call_id
        if qty is not UNSET:
            field_dict["qty"] = qty
        if emptied_at is not UNSET:
            field_dict["emptiedAt"] = emptied_at
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if document_id is not UNSET:
            field_dict["documentId"] = document_id
        if document_code is not UNSET:
            field_dict["documentCode"] = document_code
        if order_status is not UNSET:
            field_dict["orderStatus"] = order_status
        if request_status is not UNSET:
            field_dict["requestStatus"] = request_status
        if error is not UNSET:
            field_dict["error"] = error
        if can_create_again is not UNSET:
            field_dict["canCreateAgain"] = can_create_again
        if is_late is not UNSET:
            field_dict["isLate"] = is_late

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        no = d.pop("no", UNSET)

        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        _state = d.pop("state", UNSET)
        state: KanbanCardDtoState | Unset
        if isinstance(_state,  Unset):
            state = UNSET
        else:
            state = check_kanban_card_dto_state(_state)




        def _parse_call_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                call_id_type_0 = UUID(data)



                return call_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        call_id = _parse_call_id(d.pop("callId", UNSET))


        qty = d.pop("qty", UNSET)

        def _parse_emptied_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                emptied_at_type_0 = datetime.datetime.fromisoformat(data)



                return emptied_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        emptied_at = _parse_emptied_at(d.pop("emptiedAt", UNSET))


        def _parse_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)



                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        started_at = _parse_started_at(d.pop("startedAt", UNSET))


        def _parse_document_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                document_id_type_0 = UUID(data)



                return document_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        document_id = _parse_document_id(d.pop("documentId", UNSET))


        def _parse_document_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        document_code = _parse_document_code(d.pop("documentCode", UNSET))


        _order_status = d.pop("orderStatus", UNSET)
        order_status: KanbanCardDtoOrderStatus | Unset
        if isinstance(_order_status,  Unset):
            order_status = UNSET
        else:
            order_status = check_kanban_card_dto_order_status(_order_status)




        _request_status = d.pop("requestStatus", UNSET)
        request_status: KanbanCardDtoRequestStatus | Unset
        if isinstance(_request_status,  Unset):
            request_status = UNSET
        else:
            request_status = check_kanban_card_dto_request_status(_request_status)




        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))


        can_create_again = d.pop("canCreateAgain", UNSET)

        is_late = d.pop("isLate", UNSET)

        kanban_card_dto = cls(
            no=no,
            code=code,
            state=state,
            call_id=call_id,
            qty=qty,
            emptied_at=emptied_at,
            started_at=started_at,
            document_id=document_id,
            document_code=document_code,
            order_status=order_status,
            request_status=request_status,
            error=error,
            can_create_again=can_create_again,
            is_late=is_late,
        )

        return kanban_card_dto

