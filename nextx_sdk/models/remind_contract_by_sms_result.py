from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="RemindContractBySmsResult")



@_attrs_define
class RemindContractBySmsResult:
    

    notified_count: int | Unset = UNSET
    """ Số người đã được nhắc """
    skipped_signed_count: int | Unset = UNSET
    """ Số người bỏ qua vì đã ký """
    status_field_readable: bool | Unset = UNSET
    """ Đọc được trạng thái từ nhà cung cấp """





    def to_dict(self) -> dict[str, Any]:
        notified_count = self.notified_count

        skipped_signed_count = self.skipped_signed_count

        status_field_readable = self.status_field_readable


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if notified_count is not UNSET:
            field_dict["notifiedCount"] = notified_count
        if skipped_signed_count is not UNSET:
            field_dict["skippedSignedCount"] = skipped_signed_count
        if status_field_readable is not UNSET:
            field_dict["statusFieldReadable"] = status_field_readable

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        notified_count = d.pop("notifiedCount", UNSET)

        skipped_signed_count = d.pop("skippedSignedCount", UNSET)

        status_field_readable = d.pop("statusFieldReadable", UNSET)

        remind_contract_by_sms_result = cls(
            notified_count=notified_count,
            skipped_signed_count=skipped_signed_count,
            status_field_readable=status_field_readable,
        )

        return remind_contract_by_sms_result

