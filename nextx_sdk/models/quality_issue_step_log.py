from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.quality_issue_step_log_step import check_quality_issue_step_log_step
from ..models.quality_issue_step_log_step import QualityIssueStepLogStep
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="QualityIssueStepLog")



@_attrs_define
class QualityIssueStepLog:
    

    step: QualityIssueStepLogStep | Unset = UNSET
    """ Bước xử lý: `RECORDED` đã ghi nhận, `CONTAINMENT` khoanh vùng, `ROOT_CAUSE` tìm nguyên nhân, `CORRECTION`
    khắc phục, `EFFECTIVENESS` kiểm hiệu quả, `CLOSED` đã đóng, `CANCELLED` đã huỷ """
    at: datetime.datetime | Unset = UNSET
    """ Thời điểm """
    user_id: None | Unset | UUID = UNSET
    """ Id người chuyển bước """
    note: None | str | Unset = UNSET
    """ Ghi chú """





    def to_dict(self) -> dict[str, Any]:
        step: str | Unset = UNSET
        if not isinstance(self.step, Unset):
            step = self.step


        at: str | Unset = UNSET
        if not isinstance(self.at, Unset):
            at = self.at.isoformat()

        user_id: None | str | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        elif isinstance(self.user_id, UUID):
            user_id = str(self.user_id)
        else:
            user_id = self.user_id

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if step is not UNSET:
            field_dict["step"] = step
        if at is not UNSET:
            field_dict["at"] = at
        if user_id is not UNSET:
            field_dict["userId"] = user_id
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _step = d.pop("step", UNSET)
        step: QualityIssueStepLogStep | Unset
        if isinstance(_step,  Unset):
            step = UNSET
        else:
            step = check_quality_issue_step_log_step(_step)




        _at = d.pop("at", UNSET)
        at: datetime.datetime | Unset
        if isinstance(_at,  Unset):
            at = UNSET
        else:
            at = datetime.datetime.fromisoformat(_at)




        def _parse_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                user_id_type_0 = UUID(data)



                return user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        user_id = _parse_user_id(d.pop("userId", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        quality_issue_step_log = cls(
            step=step,
            at=at,
            user_id=user_id,
            note=note,
        )

        return quality_issue_step_log

