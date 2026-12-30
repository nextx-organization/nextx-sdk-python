from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.contract_summary_dto_contract_type import check_contract_summary_dto_contract_type
from ..models.contract_summary_dto_contract_type import ContractSummaryDtoContractType
from ..models.contract_summary_dto_reference_type import check_contract_summary_dto_reference_type
from ..models.contract_summary_dto_reference_type import ContractSummaryDtoReferenceType
from ..models.contract_summary_dto_signing_method import check_contract_summary_dto_signing_method
from ..models.contract_summary_dto_signing_method import ContractSummaryDtoSigningMethod
from ..models.contract_summary_dto_status import check_contract_summary_dto_status
from ..models.contract_summary_dto_status import ContractSummaryDtoStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="ContractSummaryDto")



@_attrs_define
class ContractSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    contract_number: None | str | Unset = UNSET
    """ Số hợp đồng """
    contract_type: ContractSummaryDtoContractType | Unset = UNSET
    """ Loại hợp đồng """
    status: ContractSummaryDtoStatus | Unset = UNSET
    """ Trạng thái """
    signing_deadline: datetime.datetime | Unset = UNSET
    """ Hạn ký """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    expiry_date: datetime.datetime | None | Unset = UNSET
    """ Ngày hết hạn """
    customer_name: None | str | Unset = UNSET
    """ Tên khách hàng """
    reference_type: ContractSummaryDtoReferenceType | Unset = UNSET
    """ Loại chứng từ liên quan """
    signing_method: ContractSummaryDtoSigningMethod | Unset = UNSET
    """ Cách ký """
    document_count: int | Unset = UNSET
    """ Số tệp """
    signed_count: int | Unset = UNSET
    """ Số chữ ký đã có """
    total_sign_count: int | Unset = UNSET
    """ Tổng số chữ ký cần có """
    created_by: None | Unset | UUID = UNSET
    """ Id người tạo """
    created_by_name: None | str | Unset = UNSET
    """ Người tạo """
    updated_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    profile_template_code: None | str | Unset = UNSET
    """ Mã mẫu hồ sơ """
    contact_email: None | str | Unset = UNSET
    """ Email của khách """
    contact_phone: None | str | Unset = UNSET
    """ Số điện thoại của khách """
    reference_code: None | str | Unset = UNSET
    """ Mã chứng từ liên quan """
    reference_id: None | Unset | UUID = UNSET
    """ Id chứng từ liên quan """
    signature_matrix_available: bool | Unset = UNSET
    """ Có bảng chữ ký theo từng tệp """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        contract_number: None | str | Unset
        if isinstance(self.contract_number, Unset):
            contract_number = UNSET
        else:
            contract_number = self.contract_number

        contract_type: str | Unset = UNSET
        if not isinstance(self.contract_type, Unset):
            contract_type = self.contract_type


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        signing_deadline: str | Unset = UNSET
        if not isinstance(self.signing_deadline, Unset):
            signing_deadline = self.signing_deadline.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        expiry_date: None | str | Unset
        if isinstance(self.expiry_date, Unset):
            expiry_date = UNSET
        elif isinstance(self.expiry_date, datetime.datetime):
            expiry_date = self.expiry_date.isoformat()
        else:
            expiry_date = self.expiry_date

        customer_name: None | str | Unset
        if isinstance(self.customer_name, Unset):
            customer_name = UNSET
        else:
            customer_name = self.customer_name

        reference_type: str | Unset = UNSET
        if not isinstance(self.reference_type, Unset):
            reference_type = self.reference_type


        signing_method: str | Unset = UNSET
        if not isinstance(self.signing_method, Unset):
            signing_method = self.signing_method


        document_count = self.document_count

        signed_count = self.signed_count

        total_sign_count = self.total_sign_count

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        elif isinstance(self.created_by, UUID):
            created_by = str(self.created_by)
        else:
            created_by = self.created_by

        created_by_name: None | str | Unset
        if isinstance(self.created_by_name, Unset):
            created_by_name = UNSET
        else:
            created_by_name = self.created_by_name

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        profile_template_code: None | str | Unset
        if isinstance(self.profile_template_code, Unset):
            profile_template_code = UNSET
        else:
            profile_template_code = self.profile_template_code

        contact_email: None | str | Unset
        if isinstance(self.contact_email, Unset):
            contact_email = UNSET
        else:
            contact_email = self.contact_email

        contact_phone: None | str | Unset
        if isinstance(self.contact_phone, Unset):
            contact_phone = UNSET
        else:
            contact_phone = self.contact_phone

        reference_code: None | str | Unset
        if isinstance(self.reference_code, Unset):
            reference_code = UNSET
        else:
            reference_code = self.reference_code

        reference_id: None | str | Unset
        if isinstance(self.reference_id, Unset):
            reference_id = UNSET
        elif isinstance(self.reference_id, UUID):
            reference_id = str(self.reference_id)
        else:
            reference_id = self.reference_id

        signature_matrix_available = self.signature_matrix_available


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if contract_number is not UNSET:
            field_dict["contractNumber"] = contract_number
        if contract_type is not UNSET:
            field_dict["contractType"] = contract_type
        if status is not UNSET:
            field_dict["status"] = status
        if signing_deadline is not UNSET:
            field_dict["signingDeadline"] = signing_deadline
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if expiry_date is not UNSET:
            field_dict["expiryDate"] = expiry_date
        if customer_name is not UNSET:
            field_dict["customerName"] = customer_name
        if reference_type is not UNSET:
            field_dict["referenceType"] = reference_type
        if signing_method is not UNSET:
            field_dict["signingMethod"] = signing_method
        if document_count is not UNSET:
            field_dict["documentCount"] = document_count
        if signed_count is not UNSET:
            field_dict["signedCount"] = signed_count
        if total_sign_count is not UNSET:
            field_dict["totalSignCount"] = total_sign_count
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_by_name is not UNSET:
            field_dict["createdByName"] = created_by_name
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if profile_template_code is not UNSET:
            field_dict["profileTemplateCode"] = profile_template_code
        if contact_email is not UNSET:
            field_dict["contactEmail"] = contact_email
        if contact_phone is not UNSET:
            field_dict["contactPhone"] = contact_phone
        if reference_code is not UNSET:
            field_dict["referenceCode"] = reference_code
        if reference_id is not UNSET:
            field_dict["referenceId"] = reference_id
        if signature_matrix_available is not UNSET:
            field_dict["signatureMatrixAvailable"] = signature_matrix_available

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




        def _parse_contract_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_number = _parse_contract_number(d.pop("contractNumber", UNSET))


        _contract_type = d.pop("contractType", UNSET)
        contract_type: ContractSummaryDtoContractType | Unset
        if isinstance(_contract_type,  Unset):
            contract_type = UNSET
        else:
            contract_type = check_contract_summary_dto_contract_type(_contract_type)




        _status = d.pop("status", UNSET)
        status: ContractSummaryDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_contract_summary_dto_status(_status)




        _signing_deadline = d.pop("signingDeadline", UNSET)
        signing_deadline: datetime.datetime | Unset
        if isinstance(_signing_deadline,  Unset):
            signing_deadline = UNSET
        else:
            signing_deadline = datetime.datetime.fromisoformat(_signing_deadline)




        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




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


        def _parse_customer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_name = _parse_customer_name(d.pop("customerName", UNSET))


        _reference_type = d.pop("referenceType", UNSET)
        reference_type: ContractSummaryDtoReferenceType | Unset
        if isinstance(_reference_type,  Unset):
            reference_type = UNSET
        else:
            reference_type = check_contract_summary_dto_reference_type(_reference_type)




        _signing_method = d.pop("signingMethod", UNSET)
        signing_method: ContractSummaryDtoSigningMethod | Unset
        if isinstance(_signing_method,  Unset):
            signing_method = UNSET
        else:
            signing_method = check_contract_summary_dto_signing_method(_signing_method)




        document_count = d.pop("documentCount", UNSET)

        signed_count = d.pop("signedCount", UNSET)

        total_sign_count = d.pop("totalSignCount", UNSET)

        def _parse_created_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_by_type_0 = UUID(data)



                return created_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        created_by = _parse_created_by(d.pop("createdBy", UNSET))


        def _parse_created_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_name = _parse_created_by_name(d.pop("createdByName", UNSET))


        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        def _parse_profile_template_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        profile_template_code = _parse_profile_template_code(d.pop("profileTemplateCode", UNSET))


        def _parse_contact_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_email = _parse_contact_email(d.pop("contactEmail", UNSET))


        def _parse_contact_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_phone = _parse_contact_phone(d.pop("contactPhone", UNSET))


        def _parse_reference_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reference_code = _parse_reference_code(d.pop("referenceCode", UNSET))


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


        signature_matrix_available = d.pop("signatureMatrixAvailable", UNSET)

        contract_summary_dto = cls(
            id=id,
            contract_number=contract_number,
            contract_type=contract_type,
            status=status,
            signing_deadline=signing_deadline,
            created_at=created_at,
            expiry_date=expiry_date,
            customer_name=customer_name,
            reference_type=reference_type,
            signing_method=signing_method,
            document_count=document_count,
            signed_count=signed_count,
            total_sign_count=total_sign_count,
            created_by=created_by,
            created_by_name=created_by_name,
            updated_at=updated_at,
            profile_template_code=profile_template_code,
            contact_email=contact_email,
            contact_phone=contact_phone,
            reference_code=reference_code,
            reference_id=reference_id,
            signature_matrix_available=signature_matrix_available,
        )

        return contract_summary_dto

