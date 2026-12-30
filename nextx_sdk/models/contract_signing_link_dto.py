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






T = TypeVar("T", bound="ContractSigningLinkDto")



@_attrs_define
class ContractSigningLinkDto:
    

    signer_code: None | str | Unset = UNSET
    """ Mã người ký """
    signer_name: None | str | Unset = UNSET
    """ Tên người ký """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    sign_url: None | str | Unset = UNSET
    """ Đường dẫn ký """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    status_id: int | None | Unset = UNSET
    """ Id trạng thái """
    expires_at: datetime.datetime | None | Unset = UNSET
    """ Hết hạn lúc """
    sign_order: int | None | Unset = UNSET
    """ Thứ tự ký """
    signer_id: None | Unset | UUID = UNSET
    """ Id người ký """
    party_side: None | str | Unset = UNSET
    """ Người ký thuộc bên nào: `A`, `B`, `WITNESS` làm chứng """
    signer_guid: None | str | Unset = UNSET
    """ Mã người ký bên nhà cung cấp chữ ký """





    def to_dict(self) -> dict[str, Any]:
        signer_code: None | str | Unset
        if isinstance(self.signer_code, Unset):
            signer_code = UNSET
        else:
            signer_code = self.signer_code

        signer_name: None | str | Unset
        if isinstance(self.signer_name, Unset):
            signer_name = UNSET
        else:
            signer_name = self.signer_name

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        sign_url: None | str | Unset
        if isinstance(self.sign_url, Unset):
            sign_url = UNSET
        else:
            sign_url = self.sign_url

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        status_id: int | None | Unset
        if isinstance(self.status_id, Unset):
            status_id = UNSET
        else:
            status_id = self.status_id

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        sign_order: int | None | Unset
        if isinstance(self.sign_order, Unset):
            sign_order = UNSET
        else:
            sign_order = self.sign_order

        signer_id: None | str | Unset
        if isinstance(self.signer_id, Unset):
            signer_id = UNSET
        elif isinstance(self.signer_id, UUID):
            signer_id = str(self.signer_id)
        else:
            signer_id = self.signer_id

        party_side: None | str | Unset
        if isinstance(self.party_side, Unset):
            party_side = UNSET
        else:
            party_side = self.party_side

        signer_guid: None | str | Unset
        if isinstance(self.signer_guid, Unset):
            signer_guid = UNSET
        else:
            signer_guid = self.signer_guid


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if signer_code is not UNSET:
            field_dict["signerCode"] = signer_code
        if signer_name is not UNSET:
            field_dict["signerName"] = signer_name
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
        if sign_url is not UNSET:
            field_dict["signUrl"] = sign_url
        if status is not UNSET:
            field_dict["status"] = status
        if status_id is not UNSET:
            field_dict["statusId"] = status_id
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if sign_order is not UNSET:
            field_dict["signOrder"] = sign_order
        if signer_id is not UNSET:
            field_dict["signerId"] = signer_id
        if party_side is not UNSET:
            field_dict["partySide"] = party_side
        if signer_guid is not UNSET:
            field_dict["signerGuid"] = signer_guid

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_signer_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signer_code = _parse_signer_code(d.pop("signerCode", UNSET))


        def _parse_signer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signer_name = _parse_signer_name(d.pop("signerName", UNSET))


        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        def _parse_sign_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sign_url = _parse_sign_url(d.pop("signUrl", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_status_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        status_id = _parse_status_id(d.pop("statusId", UNSET))


        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))


        def _parse_sign_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sign_order = _parse_sign_order(d.pop("signOrder", UNSET))


        def _parse_signer_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                signer_id_type_0 = UUID(data)



                return signer_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        signer_id = _parse_signer_id(d.pop("signerId", UNSET))


        def _parse_party_side(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        party_side = _parse_party_side(d.pop("partySide", UNSET))


        def _parse_signer_guid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signer_guid = _parse_signer_guid(d.pop("signerGuid", UNSET))


        contract_signing_link_dto = cls(
            signer_code=signer_code,
            signer_name=signer_name,
            email=email,
            phone=phone,
            sign_url=sign_url,
            status=status,
            status_id=status_id,
            expires_at=expires_at,
            sign_order=sign_order,
            signer_id=signer_id,
            party_side=party_side,
            signer_guid=signer_guid,
        )

        return contract_signing_link_dto

