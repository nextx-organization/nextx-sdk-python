from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ContractApprovalQueueSettingsDto")



@_attrs_define
class ContractApprovalQueueSettingsDto:
    

    approval_queue_enabled: bool
    approval_queue_types: list[str] | None
    approval_expiry_days: int
    approval_only_with_discount: bool





    def to_dict(self) -> dict[str, Any]:
        approval_queue_enabled = self.approval_queue_enabled

        approval_queue_types: list[str] | None
        if isinstance(self.approval_queue_types, list):
            approval_queue_types = self.approval_queue_types


        else:
            approval_queue_types = self.approval_queue_types

        approval_expiry_days = self.approval_expiry_days

        approval_only_with_discount = self.approval_only_with_discount


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "approvalQueueEnabled": approval_queue_enabled,
            "approvalQueueTypes": approval_queue_types,
            "approvalExpiryDays": approval_expiry_days,
            "approvalOnlyWithDiscount": approval_only_with_discount,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        approval_queue_enabled = d.pop("approvalQueueEnabled")

        def _parse_approval_queue_types(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                approval_queue_types_type_0 = cast(list[str], data)

                return approval_queue_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        approval_queue_types = _parse_approval_queue_types(d.pop("approvalQueueTypes"))


        approval_expiry_days = d.pop("approvalExpiryDays")

        approval_only_with_discount = d.pop("approvalOnlyWithDiscount")

        contract_approval_queue_settings_dto = cls(
            approval_queue_enabled=approval_queue_enabled,
            approval_queue_types=approval_queue_types,
            approval_expiry_days=approval_expiry_days,
            approval_only_with_discount=approval_only_with_discount,
        )

        return contract_approval_queue_settings_dto

