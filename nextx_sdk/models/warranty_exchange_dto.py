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






T = TypeVar("T", bound="WarrantyExchangeDto")



@_attrs_define
class WarrantyExchangeDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    exchange_code: None | str | Unset = UNSET
    """ Mã phiếu đổi """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    old_serial: None | str | Unset = UNSET
    """ Số sê-ri cũ """
    new_serial: None | str | Unset = UNSET
    """ Số sê-ri mới """
    warranty_claim_id: None | Unset | UUID = UNSET
    """ Id lần bảo hành """
    reason: None | str | Unset = UNSET
    """ Lý do """
    exchanged_at: datetime.datetime | Unset = UNSET
    """ Thời điểm đổi """
    created_by: UUID | Unset = UNSET
    """ Id người tạo """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        exchange_code: None | str | Unset
        if isinstance(self.exchange_code, Unset):
            exchange_code = UNSET
        else:
            exchange_code = self.exchange_code

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        old_serial: None | str | Unset
        if isinstance(self.old_serial, Unset):
            old_serial = UNSET
        else:
            old_serial = self.old_serial

        new_serial: None | str | Unset
        if isinstance(self.new_serial, Unset):
            new_serial = UNSET
        else:
            new_serial = self.new_serial

        warranty_claim_id: None | str | Unset
        if isinstance(self.warranty_claim_id, Unset):
            warranty_claim_id = UNSET
        elif isinstance(self.warranty_claim_id, UUID):
            warranty_claim_id = str(self.warranty_claim_id)
        else:
            warranty_claim_id = self.warranty_claim_id

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        exchanged_at: str | Unset = UNSET
        if not isinstance(self.exchanged_at, Unset):
            exchanged_at = self.exchanged_at.isoformat()

        created_by: str | Unset = UNSET
        if not isinstance(self.created_by, Unset):
            created_by = str(self.created_by)


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if exchange_code is not UNSET:
            field_dict["exchangeCode"] = exchange_code
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if old_serial is not UNSET:
            field_dict["oldSerial"] = old_serial
        if new_serial is not UNSET:
            field_dict["newSerial"] = new_serial
        if warranty_claim_id is not UNSET:
            field_dict["warrantyClaimId"] = warranty_claim_id
        if reason is not UNSET:
            field_dict["reason"] = reason
        if exchanged_at is not UNSET:
            field_dict["exchangedAt"] = exchanged_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_exchange_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        exchange_code = _parse_exchange_code(d.pop("exchangeCode", UNSET))


        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        def _parse_old_serial(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        old_serial = _parse_old_serial(d.pop("oldSerial", UNSET))


        def _parse_new_serial(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        new_serial = _parse_new_serial(d.pop("newSerial", UNSET))


        def _parse_warranty_claim_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                warranty_claim_id_type_0 = UUID(data)



                return warranty_claim_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        warranty_claim_id = _parse_warranty_claim_id(d.pop("warrantyClaimId", UNSET))


        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        _exchanged_at = d.pop("exchangedAt", UNSET)
        exchanged_at: datetime.datetime | Unset
        if isinstance(_exchanged_at,  Unset):
            exchanged_at = UNSET
        else:
            exchanged_at = datetime.datetime.fromisoformat(_exchanged_at)




        _created_by = d.pop("createdBy", UNSET)
        created_by: UUID | Unset
        if isinstance(_created_by,  Unset):
            created_by = UNSET
        else:
            created_by = UUID(_created_by)




        warranty_exchange_dto = cls(
            id=id,
            exchange_code=exchange_code,
            branch_id=branch_id,
            old_serial=old_serial,
            new_serial=new_serial,
            warranty_claim_id=warranty_claim_id,
            reason=reason,
            exchanged_at=exchanged_at,
            created_by=created_by,
        )

        return warranty_exchange_dto

