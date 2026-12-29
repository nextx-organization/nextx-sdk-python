from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.signer_input_dto_party_side import check_signer_input_dto_party_side
from ..models.signer_input_dto_party_side import SignerInputDtoPartySide
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="SignerInputDto")



@_attrs_define
class SignerInputDto:
    

    full_name: None | str
    """ Họ và tên """
    email: None | str
    """ Địa chỉ email """
    role: None | str
    """ Vai trò """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    party_side: SignerInputDtoPartySide | Unset = UNSET
    """ Người ký thuộc bên nào: `A`, `B`, `WITNESS` làm chứng """
    identify_code: None | str | Unset = UNSET
    """ Số căn cước hoặc mã số thuế của người ký """
    contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """





    def to_dict(self) -> dict[str, Any]:
        full_name: None | str
        full_name = self.full_name

        email: None | str
        email = self.email

        role: None | str
        role = self.role

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        party_side: str | Unset = UNSET
        if not isinstance(self.party_side, Unset):
            party_side = self.party_side


        identify_code: None | str | Unset
        if isinstance(self.identify_code, Unset):
            identify_code = UNSET
        else:
            identify_code = self.identify_code

        contact_id: None | str | Unset
        if isinstance(self.contact_id, Unset):
            contact_id = UNSET
        elif isinstance(self.contact_id, UUID):
            contact_id = str(self.contact_id)
        else:
            contact_id = self.contact_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "fullName": full_name,
            "email": email,
            "role": role,
        })
        if phone is not UNSET:
            field_dict["phone"] = phone
        if party_side is not UNSET:
            field_dict["partySide"] = party_side
        if identify_code is not UNSET:
            field_dict["identifyCode"] = identify_code
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_full_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        full_name = _parse_full_name(d.pop("fullName"))


        def _parse_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email = _parse_email(d.pop("email"))


        def _parse_role(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        role = _parse_role(d.pop("role"))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        _party_side = d.pop("partySide", UNSET)
        party_side: SignerInputDtoPartySide | Unset
        if isinstance(_party_side,  Unset):
            party_side = UNSET
        else:
            party_side = check_signer_input_dto_party_side(_party_side)




        def _parse_identify_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        identify_code = _parse_identify_code(d.pop("identifyCode", UNSET))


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


        signer_input_dto = cls(
            full_name=full_name,
            email=email,
            role=role,
            phone=phone,
            party_side=party_side,
            identify_code=identify_code,
            contact_id=contact_id,
        )

        return signer_input_dto

