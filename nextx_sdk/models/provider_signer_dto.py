from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.provider_signer_dto_type_sign_id import check_provider_signer_dto_type_sign_id
from ..models.provider_signer_dto_type_sign_id import ProviderSignerDtoTypeSignId
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ProviderSignerDto")



@_attrs_define
class ProviderSignerDto:
    

    signer_guid: None | str
    """ Mã người ký bên nhà cung cấp chữ ký """
    signer_name: None | str
    """ Tên người ký """
    email: None | str
    """ Địa chỉ email """
    phone_number: None | str | Unset = UNSET
    """ Số điện thoại """
    identify_code: None | str | Unset = UNSET
    """ Số căn cước hoặc mã số thuế của người ký """
    address: None | str | Unset = UNSET
    """ Địa chỉ """
    type_sign_id: ProviderSignerDtoTypeSignId | Unset = UNSET
    """ Hình thức ký """





    def to_dict(self) -> dict[str, Any]:
        signer_guid: None | str
        signer_guid = self.signer_guid

        signer_name: None | str
        signer_name = self.signer_name

        email: None | str
        email = self.email

        phone_number: None | str | Unset
        if isinstance(self.phone_number, Unset):
            phone_number = UNSET
        else:
            phone_number = self.phone_number

        identify_code: None | str | Unset
        if isinstance(self.identify_code, Unset):
            identify_code = UNSET
        else:
            identify_code = self.identify_code

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        type_sign_id: int | Unset = UNSET
        if not isinstance(self.type_sign_id, Unset):
            type_sign_id = self.type_sign_id



        field_dict: dict[str, Any] = {}

        field_dict.update({
            "signerGuid": signer_guid,
            "signerName": signer_name,
            "email": email,
        })
        if phone_number is not UNSET:
            field_dict["phoneNumber"] = phone_number
        if identify_code is not UNSET:
            field_dict["identifyCode"] = identify_code
        if address is not UNSET:
            field_dict["address"] = address
        if type_sign_id is not UNSET:
            field_dict["typeSignId"] = type_sign_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_signer_guid(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        signer_guid = _parse_signer_guid(d.pop("signerGuid"))


        def _parse_signer_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        signer_name = _parse_signer_name(d.pop("signerName"))


        def _parse_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email = _parse_email(d.pop("email"))


        def _parse_phone_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_number = _parse_phone_number(d.pop("phoneNumber", UNSET))


        def _parse_identify_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        identify_code = _parse_identify_code(d.pop("identifyCode", UNSET))


        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))


        _type_sign_id = d.pop("typeSignId", UNSET)
        type_sign_id: ProviderSignerDtoTypeSignId | Unset
        if isinstance(_type_sign_id,  Unset):
            type_sign_id = UNSET
        else:
            type_sign_id = check_provider_signer_dto_type_sign_id(_type_sign_id)




        provider_signer_dto = cls(
            signer_guid=signer_guid,
            signer_name=signer_name,
            email=email,
            phone_number=phone_number,
            identify_code=identify_code,
            address=address,
            type_sign_id=type_sign_id,
        )

        return provider_signer_dto

