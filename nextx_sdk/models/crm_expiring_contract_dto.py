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






T = TypeVar("T", bound="CrmExpiringContractDto")



@_attrs_define
class CrmExpiringContractDto:
    

    contract_id: UUID | Unset = UNSET
    """ Id hợp đồng """
    code: None | str | Unset = UNSET
    """ Mã """
    contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    value: float | Unset = UNSET
    """ Giá trị """
    expiry_date: datetime.date | Unset = UNSET
    """ Ngày hết hạn """
    assignee_id: UUID | Unset = UNSET
    """ Id người được giao """
    contacted_recently: bool | Unset = UNSET
    """ Gần đây đã liên hệ khách chưa """





    def to_dict(self) -> dict[str, Any]:
        contract_id: str | Unset = UNSET
        if not isinstance(self.contract_id, Unset):
            contract_id = str(self.contract_id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        contact_id: None | str | Unset
        if isinstance(self.contact_id, Unset):
            contact_id = UNSET
        elif isinstance(self.contact_id, UUID):
            contact_id = str(self.contact_id)
        else:
            contact_id = self.contact_id

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

        value = self.value

        expiry_date: str | Unset = UNSET
        if not isinstance(self.expiry_date, Unset):
            expiry_date = self.expiry_date.isoformat()

        assignee_id: str | Unset = UNSET
        if not isinstance(self.assignee_id, Unset):
            assignee_id = str(self.assignee_id)

        contacted_recently = self.contacted_recently


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if code is not UNSET:
            field_dict["code"] = code
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if value is not UNSET:
            field_dict["value"] = value
        if expiry_date is not UNSET:
            field_dict["expiryDate"] = expiry_date
        if assignee_id is not UNSET:
            field_dict["assigneeId"] = assignee_id
        if contacted_recently is not UNSET:
            field_dict["contactedRecently"] = contacted_recently

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _contract_id = d.pop("contractId", UNSET)
        contract_id: UUID | Unset
        if isinstance(_contract_id,  Unset):
            contract_id = UNSET
        else:
            contract_id = UUID(_contract_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_contact_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contact_id_type_0 = UUID(data)



                return contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        contact_id = _parse_contact_id(d.pop("contactId", UNSET))


        def _parse_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name = _parse_contact_name(d.pop("contactName", UNSET))


        value = d.pop("value", UNSET)

        _expiry_date = d.pop("expiryDate", UNSET)
        expiry_date: datetime.date | Unset
        if isinstance(_expiry_date,  Unset):
            expiry_date = UNSET
        else:
            expiry_date = datetime.date.fromisoformat(_expiry_date)




        _assignee_id = d.pop("assigneeId", UNSET)
        assignee_id: UUID | Unset
        if isinstance(_assignee_id,  Unset):
            assignee_id = UNSET
        else:
            assignee_id = UUID(_assignee_id)




        contacted_recently = d.pop("contactedRecently", UNSET)

        crm_expiring_contract_dto = cls(
            contract_id=contract_id,
            code=code,
            contact_id=contact_id,
            contact_name=contact_name,
            value=value,
            expiry_date=expiry_date,
            assignee_id=assignee_id,
            contacted_recently=contacted_recently,
        )

        return crm_expiring_contract_dto

