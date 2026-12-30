from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SurveyGroupReportRowDto")



@_attrs_define
class SurveyGroupReportRowDto:
    

    key: None | str | Unset = UNSET
    """ Mã """
    label: None | str | Unset = UNSET
    """ Nhãn hiển thị """
    groups_sent: int | Unset = UNSET
    """ Số nhóm chat đã gửi khảo sát """
    groups_responded: int | Unset = UNSET
    """ Số nhóm chat đã trả lời """
    responses: int | Unset = UNSET
    """ Số câu trả lời """
    average_rating: float | None | Unset = UNSET
    """ Điểm đánh giá trung bình """
    resolved: int | Unset = UNSET
    """ Số câu trả lời "đã xử lý xong" """
    partial: int | Unset = UNSET
    """ Số câu trả lời "xử lý được một phần" """
    unresolved: int | Unset = UNSET
    """ Số câu trả lời "chưa xử lý xong" """
    callback: int | Unset = UNSET
    """ Số khách muốn được gọi lại """
    urgent: int | Unset = UNSET
    """ Số câu trả lời cần xử lý ngay """
    review: int | Unset = UNSET
    """ Số câu trả lời cần xem lại """
    average_wait_minutes: int | None | Unset = UNSET
    """ Số phút chờ trung bình """





    def to_dict(self) -> dict[str, Any]:
        key: None | str | Unset
        if isinstance(self.key, Unset):
            key = UNSET
        else:
            key = self.key

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        groups_sent = self.groups_sent

        groups_responded = self.groups_responded

        responses = self.responses

        average_rating: float | None | Unset
        if isinstance(self.average_rating, Unset):
            average_rating = UNSET
        else:
            average_rating = self.average_rating

        resolved = self.resolved

        partial = self.partial

        unresolved = self.unresolved

        callback = self.callback

        urgent = self.urgent

        review = self.review

        average_wait_minutes: int | None | Unset
        if isinstance(self.average_wait_minutes, Unset):
            average_wait_minutes = UNSET
        else:
            average_wait_minutes = self.average_wait_minutes


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if key is not UNSET:
            field_dict["key"] = key
        if label is not UNSET:
            field_dict["label"] = label
        if groups_sent is not UNSET:
            field_dict["groupsSent"] = groups_sent
        if groups_responded is not UNSET:
            field_dict["groupsResponded"] = groups_responded
        if responses is not UNSET:
            field_dict["responses"] = responses
        if average_rating is not UNSET:
            field_dict["averageRating"] = average_rating
        if resolved is not UNSET:
            field_dict["resolved"] = resolved
        if partial is not UNSET:
            field_dict["partial"] = partial
        if unresolved is not UNSET:
            field_dict["unresolved"] = unresolved
        if callback is not UNSET:
            field_dict["callback"] = callback
        if urgent is not UNSET:
            field_dict["urgent"] = urgent
        if review is not UNSET:
            field_dict["review"] = review
        if average_wait_minutes is not UNSET:
            field_dict["averageWaitMinutes"] = average_wait_minutes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key = _parse_key(d.pop("key", UNSET))


        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


        groups_sent = d.pop("groupsSent", UNSET)

        groups_responded = d.pop("groupsResponded", UNSET)

        responses = d.pop("responses", UNSET)

        def _parse_average_rating(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        average_rating = _parse_average_rating(d.pop("averageRating", UNSET))


        resolved = d.pop("resolved", UNSET)

        partial = d.pop("partial", UNSET)

        unresolved = d.pop("unresolved", UNSET)

        callback = d.pop("callback", UNSET)

        urgent = d.pop("urgent", UNSET)

        review = d.pop("review", UNSET)

        def _parse_average_wait_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        average_wait_minutes = _parse_average_wait_minutes(d.pop("averageWaitMinutes", UNSET))


        survey_group_report_row_dto = cls(
            key=key,
            label=label,
            groups_sent=groups_sent,
            groups_responded=groups_responded,
            responses=responses,
            average_rating=average_rating,
            resolved=resolved,
            partial=partial,
            unresolved=unresolved,
            callback=callback,
            urgent=urgent,
            review=review,
            average_wait_minutes=average_wait_minutes,
        )

        return survey_group_report_row_dto

