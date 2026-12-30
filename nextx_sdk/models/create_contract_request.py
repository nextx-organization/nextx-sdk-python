from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_contract_request_contract_type import check_create_contract_request_contract_type
from ..models.create_contract_request_contract_type import CreateContractRequestContractType
from ..models.create_contract_request_reference_type import check_create_contract_request_reference_type
from ..models.create_contract_request_reference_type import CreateContractRequestReferenceType
from ..models.create_contract_request_signing_method import check_create_contract_request_signing_method
from ..models.create_contract_request_signing_method import CreateContractRequestSigningMethod
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="CreateContractRequest")



@_attrs_define
class CreateContractRequest:
    

    signing_deadline: datetime.datetime
    """ Hạn ký """
    contract_type: CreateContractRequestContractType | Unset = UNSET
    """ Loại hợp đồng """
    reference_type: CreateContractRequestReferenceType | Unset = UNSET
    """ Loại chứng từ liên quan """
    signing_method: CreateContractRequestSigningMethod | Unset = UNSET
    """ Cách ký """
    template_id: None | Unset | UUID = UNSET
    """ Id mẫu """
    reference_id: None | Unset | UUID = UNSET
    """ Id chứng từ liên quan """
    internal_note: None | str | Unset = UNSET
    """ Ghi chú nội bộ, khách không thấy """
    variable_values_json: None | str | Unset = UNSET
    """ Giá trị điền vào mẫu hợp đồng, dạng JSON """
    effective_date: datetime.datetime | None | Unset = UNSET
    """ Ngày hiệu lực """
    expiry_date: datetime.datetime | None | Unset = UNSET
    """ Ngày hết hạn """
    profile_template_code: None | str | Unset = UNSET
    """ Mã mẫu hồ sơ """
    reference_code: None | str | Unset = UNSET
    """ Mã chứng từ liên quan """





    def to_dict(self) -> dict[str, Any]:
        signing_deadline = self.signing_deadline.isoformat()

        contract_type: str | Unset = UNSET
        if not isinstance(self.contract_type, Unset):
            contract_type = self.contract_type


        reference_type: str | Unset = UNSET
        if not isinstance(self.reference_type, Unset):
            reference_type = self.reference_type


        signing_method: str | Unset = UNSET
        if not isinstance(self.signing_method, Unset):
            signing_method = self.signing_method


        template_id: None | str | Unset
        if isinstance(self.template_id, Unset):
            template_id = UNSET
        elif isinstance(self.template_id, UUID):
            template_id = str(self.template_id)
        else:
            template_id = self.template_id

        reference_id: None | str | Unset
        if isinstance(self.reference_id, Unset):
            reference_id = UNSET
        elif isinstance(self.reference_id, UUID):
            reference_id = str(self.reference_id)
        else:
            reference_id = self.reference_id

        internal_note: None | str | Unset
        if isinstance(self.internal_note, Unset):
            internal_note = UNSET
        else:
            internal_note = self.internal_note

        variable_values_json: None | str | Unset
        if isinstance(self.variable_values_json, Unset):
            variable_values_json = UNSET
        else:
            variable_values_json = self.variable_values_json

        effective_date: None | str | Unset
        if isinstance(self.effective_date, Unset):
            effective_date = UNSET
        elif isinstance(self.effective_date, datetime.datetime):
            effective_date = self.effective_date.isoformat()
        else:
            effective_date = self.effective_date

        expiry_date: None | str | Unset
        if isinstance(self.expiry_date, Unset):
            expiry_date = UNSET
        elif isinstance(self.expiry_date, datetime.datetime):
            expiry_date = self.expiry_date.isoformat()
        else:
            expiry_date = self.expiry_date

        profile_template_code: None | str | Unset
        if isinstance(self.profile_template_code, Unset):
            profile_template_code = UNSET
        else:
            profile_template_code = self.profile_template_code

        reference_code: None | str | Unset
        if isinstance(self.reference_code, Unset):
            reference_code = UNSET
        else:
            reference_code = self.reference_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "signingDeadline": signing_deadline,
        })
        if contract_type is not UNSET:
            field_dict["contractType"] = contract_type
        if reference_type is not UNSET:
            field_dict["referenceType"] = reference_type
        if signing_method is not UNSET:
            field_dict["signingMethod"] = signing_method
        if template_id is not UNSET:
            field_dict["templateId"] = template_id
        if reference_id is not UNSET:
            field_dict["referenceId"] = reference_id
        if internal_note is not UNSET:
            field_dict["internalNote"] = internal_note
        if variable_values_json is not UNSET:
            field_dict["variableValuesJson"] = variable_values_json
        if effective_date is not UNSET:
            field_dict["effectiveDate"] = effective_date
        if expiry_date is not UNSET:
            field_dict["expiryDate"] = expiry_date
        if profile_template_code is not UNSET:
            field_dict["profileTemplateCode"] = profile_template_code
        if reference_code is not UNSET:
            field_dict["referenceCode"] = reference_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        signing_deadline = datetime.datetime.fromisoformat(d.pop("signingDeadline"))




        _contract_type = d.pop("contractType", UNSET)
        contract_type: CreateContractRequestContractType | Unset
        if isinstance(_contract_type,  Unset):
            contract_type = UNSET
        else:
            contract_type = check_create_contract_request_contract_type(_contract_type)




        _reference_type = d.pop("referenceType", UNSET)
        reference_type: CreateContractRequestReferenceType | Unset
        if isinstance(_reference_type,  Unset):
            reference_type = UNSET
        else:
            reference_type = check_create_contract_request_reference_type(_reference_type)




        _signing_method = d.pop("signingMethod", UNSET)
        signing_method: CreateContractRequestSigningMethod | Unset
        if isinstance(_signing_method,  Unset):
            signing_method = UNSET
        else:
            signing_method = check_create_contract_request_signing_method(_signing_method)




        def _parse_template_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                template_id_type_0 = UUID(data)



                return template_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        template_id = _parse_template_id(d.pop("templateId", UNSET))


        def _parse_reference_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reference_id_type_0 = UUID(data)



                return reference_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        reference_id = _parse_reference_id(d.pop("referenceId", UNSET))


        def _parse_internal_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        internal_note = _parse_internal_note(d.pop("internalNote", UNSET))


        def _parse_variable_values_json(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        variable_values_json = _parse_variable_values_json(d.pop("variableValuesJson", UNSET))


        def _parse_effective_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                effective_date_type_0 = datetime.datetime.fromisoformat(data)



                return effective_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        effective_date = _parse_effective_date(d.pop("effectiveDate", UNSET))


        def _parse_expiry_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expiry_date_type_0 = datetime.datetime.fromisoformat(data)



                return expiry_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expiry_date = _parse_expiry_date(d.pop("expiryDate", UNSET))


        def _parse_profile_template_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        profile_template_code = _parse_profile_template_code(d.pop("profileTemplateCode", UNSET))


        def _parse_reference_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference_code = _parse_reference_code(d.pop("referenceCode", UNSET))


        create_contract_request = cls(
            signing_deadline=signing_deadline,
            contract_type=contract_type,
            reference_type=reference_type,
            signing_method=signing_method,
            template_id=template_id,
            reference_id=reference_id,
            internal_note=internal_note,
            variable_values_json=variable_values_json,
            effective_date=effective_date,
            expiry_date=expiry_date,
            profile_template_code=profile_template_code,
            reference_code=reference_code,
        )

        return create_contract_request

