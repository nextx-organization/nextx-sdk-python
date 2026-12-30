from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.work_order_row_dto import WorkOrderRowDto





T = TypeVar("T", bound="WorkReviewDto")



@_attrs_define
class WorkReviewDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    order: WorkOrderRowDto | Unset = UNSET
    stars: int | Unset = UNSET
    """ Số sao """
    comment: None | str | Unset = UNSET
    """ Nhận xét """
    handled_note: None | str | Unset = UNSET
    """ Ghi chú xử lý """
    handled_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm xử lý """
    at: datetime.datetime | Unset = UNSET
    """ Thời điểm """





    def to_dict(self) -> dict[str, Any]:
        from ..models.work_order_row_dto import WorkOrderRowDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        order: dict[str, Any] | Unset = UNSET
        if not isinstance(self.order, Unset):
            order = self.order.to_dict()

        stars = self.stars

        comment: None | str | Unset
        if isinstance(self.comment, Unset):
            comment = UNSET
        else:
            comment = self.comment

        handled_note: None | str | Unset
        if isinstance(self.handled_note, Unset):
            handled_note = UNSET
        else:
            handled_note = self.handled_note

        handled_at: None | str | Unset
        if isinstance(self.handled_at, Unset):
            handled_at = UNSET
        elif isinstance(self.handled_at, datetime.datetime):
            handled_at = self.handled_at.isoformat()
        else:
            handled_at = self.handled_at

        at: str | Unset = UNSET
        if not isinstance(self.at, Unset):
            at = self.at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if order is not UNSET:
            field_dict["order"] = order
        if stars is not UNSET:
            field_dict["stars"] = stars
        if comment is not UNSET:
            field_dict["comment"] = comment
        if handled_note is not UNSET:
            field_dict["handledNote"] = handled_note
        if handled_at is not UNSET:
            field_dict["handledAt"] = handled_at
        if at is not UNSET:
            field_dict["at"] = at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_order_row_dto import WorkOrderRowDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _order = d.pop("order", UNSET)
        order: WorkOrderRowDto | Unset
        if isinstance(_order,  Unset):
            order = UNSET
        else:
            order = WorkOrderRowDto.from_dict(_order)




        stars = d.pop("stars", UNSET)

        def _parse_comment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment = _parse_comment(d.pop("comment", UNSET))


        def _parse_handled_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        handled_note = _parse_handled_note(d.pop("handledNote", UNSET))


        def _parse_handled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                handled_at_type_0 = datetime.datetime.fromisoformat(data)



                return handled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        handled_at = _parse_handled_at(d.pop("handledAt", UNSET))


        _at = d.pop("at", UNSET)
        at: datetime.datetime | Unset
        if isinstance(_at,  Unset):
            at = UNSET
        else:
            at = datetime.datetime.fromisoformat(_at)




        work_review_dto = cls(
            id=id,
            order=order,
            stars=stars,
            comment=comment,
            handled_note=handled_note,
            handled_at=handled_at,
            at=at,
        )

        return work_review_dto

