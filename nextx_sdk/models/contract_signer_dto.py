from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.contract_signer_dto_party_side import check_contract_signer_dto_party_side
from ..models.contract_signer_dto_party_side import ContractSignerDtoPartySide
from ..models.contract_signer_dto_status import check_contract_signer_dto_status
from ..models.contract_signer_dto_status import ContractSignerDtoStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="ContractSignerDto")



@_attrs_define
class ContractSignerDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    party_id: UUID | Unset = UNSET
    """ Id bên ký """
    sign_order: int | Unset = UNSET
    """ Thứ tự ký """
    status: ContractSignerDtoStatus | Unset = UNSET
    """ Trạng thái """
    signing_token: UUID | Unset = UNSET
    """ Mã truy cập trang ký; cần giữ kín """
    token_expires_at: datetime.datetime | Unset = UNSET
    """ Mã truy cập hết hạn lúc """
    signed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm ký """
    signed_ip: None | str | Unset = UNSET
    """ Địa chỉ IP lúc ký """
    party_name: None | str | Unset = UNSET
    """ Tên bên ký """
    party_title: None | str | Unset = UNSET
    """ Chức danh bên ký """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    party_side: ContractSignerDtoPartySide | Unset = UNSET
    """ Người ký thuộc bên nào: `A`, `B`, `WITNESS` làm chứng """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        party_id: str | Unset = UNSET
        if not isinstance(self.party_id, Unset):
            party_id = str(self.party_id)

        sign_order = self.sign_order

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        signing_token: str | Unset = UNSET
        if not isinstance(self.signing_token, Unset):
            signing_token = str(self.signing_token)

        token_expires_at: str | Unset = UNSET
        if not isinstance(self.token_expires_at, Unset):
            token_expires_at = self.token_expires_at.isoformat()

        signed_at: None | str | Unset
        if isinstance(self.signed_at, Unset):
            signed_at = UNSET
        elif isinstance(self.signed_at, datetime.datetime):
            signed_at = self.signed_at.isoformat()
        else:
            signed_at = self.signed_at

        signed_ip: None | str | Unset
        if isinstance(self.signed_ip, Unset):
            signed_ip = UNSET
        else:
            signed_ip = self.signed_ip

        party_name: None | str | Unset
        if isinstance(self.party_name, Unset):
            party_name = UNSET
        else:
            party_name = self.party_name

        party_title: None | str | Unset
        if isinstance(self.party_title, Unset):
            party_title = UNSET
        else:
            party_title = self.party_title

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

        party_side: str | Unset = UNSET
        if not isinstance(self.party_side, Unset):
            party_side = self.party_side



        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if party_id is not UNSET:
            field_dict["partyId"] = party_id
        if sign_order is not UNSET:
            field_dict["signOrder"] = sign_order
        if status is not UNSET:
            field_dict["status"] = status
        if signing_token is not UNSET:
            field_dict["signingToken"] = signing_token
        if token_expires_at is not UNSET:
            field_dict["tokenExpiresAt"] = token_expires_at
        if signed_at is not UNSET:
            field_dict["signedAt"] = signed_at
        if signed_ip is not UNSET:
            field_dict["signedIp"] = signed_ip
        if party_name is not UNSET:
            field_dict["partyName"] = party_name
        if party_title is not UNSET:
            field_dict["partyTitle"] = party_title
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone
        if party_side is not UNSET:
            field_dict["partySide"] = party_side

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




        _party_id = d.pop("partyId", UNSET)
        party_id: UUID | Unset
        if isinstance(_party_id,  Unset):
            party_id = UNSET
        else:
            party_id = UUID(_party_id)




        sign_order = d.pop("signOrder", UNSET)

        _status = d.pop("status", UNSET)
        status: ContractSignerDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_contract_signer_dto_status(_status)




        _signing_token = d.pop("signingToken", UNSET)
        signing_token: UUID | Unset
        if isinstance(_signing_token,  Unset):
            signing_token = UNSET
        else:
            signing_token = UUID(_signing_token)




        _token_expires_at = d.pop("tokenExpiresAt", UNSET)
        token_expires_at: datetime.datetime | Unset
        if isinstance(_token_expires_at,  Unset):
            token_expires_at = UNSET
        else:
            token_expires_at = datetime.datetime.fromisoformat(_token_expires_at)




        def _parse_signed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                signed_at_type_0 = datetime.datetime.fromisoformat(data)



                return signed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        signed_at = _parse_signed_at(d.pop("signedAt", UNSET))


        def _parse_signed_ip(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signed_ip = _parse_signed_ip(d.pop("signedIp", UNSET))


        def _parse_party_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        party_name = _parse_party_name(d.pop("partyName", UNSET))


        def _parse_party_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        party_title = _parse_party_title(d.pop("partyTitle", UNSET))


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


        _party_side = d.pop("partySide", UNSET)
        party_side: ContractSignerDtoPartySide | Unset
        if isinstance(_party_side,  Unset):
            party_side = UNSET
        else:
            party_side = check_contract_signer_dto_party_side(_party_side)




        contract_signer_dto = cls(
            id=id,
            party_id=party_id,
            sign_order=sign_order,
            status=status,
            signing_token=signing_token,
            token_expires_at=token_expires_at,
            signed_at=signed_at,
            signed_ip=signed_ip,
            party_name=party_name,
            party_title=party_title,
            email=email,
            phone=phone,
            party_side=party_side,
        )

        return contract_signer_dto

