from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.signer_sign_type_dto_type_sign_id import check_signer_sign_type_dto_type_sign_id
from ..models.signer_sign_type_dto_type_sign_id import SignerSignTypeDtoTypeSignId
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="SignerSignTypeDto")



@_attrs_define
class SignerSignTypeDto:
    

    signer_id: UUID
    """ Id người ký """
    type_sign_id: SignerSignTypeDtoTypeSignId
    """ Hình thức ký """





    def to_dict(self) -> dict[str, Any]:
        signer_id = str(self.signer_id)

        type_sign_id: int = self.type_sign_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "signerId": signer_id,
            "typeSignId": type_sign_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        signer_id = UUID(d.pop("signerId"))




        type_sign_id = check_signer_sign_type_dto_type_sign_id(d.pop("typeSignId"))




        signer_sign_type_dto = cls(
            signer_id=signer_id,
            type_sign_id=type_sign_id,
        )

        return signer_sign_type_dto

