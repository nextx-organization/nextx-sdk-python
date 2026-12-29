from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.contract_dto_contract_type import check_contract_dto_contract_type
from ..models.contract_dto_contract_type import ContractDtoContractType
from ..models.contract_dto_reference_type import check_contract_dto_reference_type
from ..models.contract_dto_reference_type import ContractDtoReferenceType
from ..models.contract_dto_signing_method import check_contract_dto_signing_method
from ..models.contract_dto_signing_method import ContractDtoSigningMethod
from ..models.contract_dto_status import check_contract_dto_status
from ..models.contract_dto_status import ContractDtoStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.contract_signer_dto import ContractSignerDto





T = TypeVar("T", bound="ContractDto")



@_attrs_define
class ContractDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    workspace_id: UUID | Unset = UNSET
    """ Id công ty trên NextX """
    contract_number: None | str | Unset = UNSET
    """ Số hợp đồng """
    contract_type: ContractDtoContractType | Unset = UNSET
    """ Loại hợp đồng """
    status: ContractDtoStatus | Unset = UNSET
    """ Trạng thái """
    signing_method: ContractDtoSigningMethod | Unset = UNSET
    """ Cách ký """
    reference_type: ContractDtoReferenceType | Unset = UNSET
    """ Loại chứng từ liên quan """
    reference_id: None | Unset | UUID = UNSET
    """ Id chứng từ liên quan """
    template_id: None | Unset | UUID = UNSET
    """ Id mẫu """
    merged_pdf_key: None | str | Unset = UNSET
    """ Khoá tệp PDF gộp """
    signed_pdf_key: None | str | Unset = UNSET
    """ Khoá tệp PDF đã ký """
    variable_values: None | str | Unset = UNSET
    """ Giá trị đã điền vào mẫu """
    signing_deadline: datetime.datetime | Unset = UNSET
    """ Hạn ký """
    sent_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm gửi """
    signed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm ký """
    expired_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hết hạn """
    cancelled_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm huỷ """
    cancellation_reason: None | str | Unset = UNSET
    """ Lý do huỷ """
    internal_note: None | str | Unset = UNSET
    """ Ghi chú nội bộ, khách không thấy """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    signers: list[ContractSignerDto] | None | Unset = UNSET
    """ Những người ký """
    effective_date: datetime.datetime | None | Unset = UNSET
    """ Ngày hiệu lực """
    expiry_date: datetime.datetime | None | Unset = UNSET
    """ Ngày hết hạn """





    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_signer_dto import ContractSignerDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        workspace_id: str | Unset = UNSET
        if not isinstance(self.workspace_id, Unset):
            workspace_id = str(self.workspace_id)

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


        signing_method: str | Unset = UNSET
        if not isinstance(self.signing_method, Unset):
            signing_method = self.signing_method


        reference_type: str | Unset = UNSET
        if not isinstance(self.reference_type, Unset):
            reference_type = self.reference_type


        reference_id: None | str | Unset
        if isinstance(self.reference_id, Unset):
            reference_id = UNSET
        elif isinstance(self.reference_id, UUID):
            reference_id = str(self.reference_id)
        else:
            reference_id = self.reference_id

        template_id: None | str | Unset
        if isinstance(self.template_id, Unset):
            template_id = UNSET
        elif isinstance(self.template_id, UUID):
            template_id = str(self.template_id)
        else:
            template_id = self.template_id

        merged_pdf_key: None | str | Unset
        if isinstance(self.merged_pdf_key, Unset):
            merged_pdf_key = UNSET
        else:
            merged_pdf_key = self.merged_pdf_key

        signed_pdf_key: None | str | Unset
        if isinstance(self.signed_pdf_key, Unset):
            signed_pdf_key = UNSET
        else:
            signed_pdf_key = self.signed_pdf_key

        variable_values: None | str | Unset
        if isinstance(self.variable_values, Unset):
            variable_values = UNSET
        else:
            variable_values = self.variable_values

        signing_deadline: str | Unset = UNSET
        if not isinstance(self.signing_deadline, Unset):
            signing_deadline = self.signing_deadline.isoformat()

        sent_at: None | str | Unset
        if isinstance(self.sent_at, Unset):
            sent_at = UNSET
        elif isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at

        signed_at: None | str | Unset
        if isinstance(self.signed_at, Unset):
            signed_at = UNSET
        elif isinstance(self.signed_at, datetime.datetime):
            signed_at = self.signed_at.isoformat()
        else:
            signed_at = self.signed_at

        expired_at: None | str | Unset
        if isinstance(self.expired_at, Unset):
            expired_at = UNSET
        elif isinstance(self.expired_at, datetime.datetime):
            expired_at = self.expired_at.isoformat()
        else:
            expired_at = self.expired_at

        cancelled_at: None | str | Unset
        if isinstance(self.cancelled_at, Unset):
            cancelled_at = UNSET
        elif isinstance(self.cancelled_at, datetime.datetime):
            cancelled_at = self.cancelled_at.isoformat()
        else:
            cancelled_at = self.cancelled_at

        cancellation_reason: None | str | Unset
        if isinstance(self.cancellation_reason, Unset):
            cancellation_reason = UNSET
        else:
            cancellation_reason = self.cancellation_reason

        internal_note: None | str | Unset
        if isinstance(self.internal_note, Unset):
            internal_note = UNSET
        else:
            internal_note = self.internal_note

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        signers: list[dict[str, Any]] | None | Unset
        if isinstance(self.signers, Unset):
            signers = UNSET
        elif isinstance(self.signers, list):
            signers = []
            for signers_type_0_item_data in self.signers:
                signers_type_0_item = signers_type_0_item_data.to_dict()
                signers.append(signers_type_0_item)


        else:
            signers = self.signers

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


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if workspace_id is not UNSET:
            field_dict["workspaceId"] = workspace_id
        if contract_number is not UNSET:
            field_dict["contractNumber"] = contract_number
        if contract_type is not UNSET:
            field_dict["contractType"] = contract_type
        if status is not UNSET:
            field_dict["status"] = status
        if signing_method is not UNSET:
            field_dict["signingMethod"] = signing_method
        if reference_type is not UNSET:
            field_dict["referenceType"] = reference_type
        if reference_id is not UNSET:
            field_dict["referenceId"] = reference_id
        if template_id is not UNSET:
            field_dict["templateId"] = template_id
        if merged_pdf_key is not UNSET:
            field_dict["mergedPdfKey"] = merged_pdf_key
        if signed_pdf_key is not UNSET:
            field_dict["signedPdfKey"] = signed_pdf_key
        if variable_values is not UNSET:
            field_dict["variableValues"] = variable_values
        if signing_deadline is not UNSET:
            field_dict["signingDeadline"] = signing_deadline
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at
        if signed_at is not UNSET:
            field_dict["signedAt"] = signed_at
        if expired_at is not UNSET:
            field_dict["expiredAt"] = expired_at
        if cancelled_at is not UNSET:
            field_dict["cancelledAt"] = cancelled_at
        if cancellation_reason is not UNSET:
            field_dict["cancellationReason"] = cancellation_reason
        if internal_note is not UNSET:
            field_dict["internalNote"] = internal_note
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if signers is not UNSET:
            field_dict["signers"] = signers
        if effective_date is not UNSET:
            field_dict["effectiveDate"] = effective_date
        if expiry_date is not UNSET:
            field_dict["expiryDate"] = expiry_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_signer_dto import ContractSignerDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _workspace_id = d.pop("workspaceId", UNSET)
        workspace_id: UUID | Unset
        if isinstance(_workspace_id,  Unset):
            workspace_id = UNSET
        else:
            workspace_id = UUID(_workspace_id)




        def _parse_contract_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_number = _parse_contract_number(d.pop("contractNumber", UNSET))


        _contract_type = d.pop("contractType", UNSET)
        contract_type: ContractDtoContractType | Unset
        if isinstance(_contract_type,  Unset):
            contract_type = UNSET
        else:
            contract_type = check_contract_dto_contract_type(_contract_type)




        _status = d.pop("status", UNSET)
        status: ContractDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_contract_dto_status(_status)




        _signing_method = d.pop("signingMethod", UNSET)
        signing_method: ContractDtoSigningMethod | Unset
        if isinstance(_signing_method,  Unset):
            signing_method = UNSET
        else:
            signing_method = check_contract_dto_signing_method(_signing_method)




        _reference_type = d.pop("referenceType", UNSET)
        reference_type: ContractDtoReferenceType | Unset
        if isinstance(_reference_type,  Unset):
            reference_type = UNSET
        else:
            reference_type = check_contract_dto_reference_type(_reference_type)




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


        def _parse_merged_pdf_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        merged_pdf_key = _parse_merged_pdf_key(d.pop("mergedPdfKey", UNSET))


        def _parse_signed_pdf_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signed_pdf_key = _parse_signed_pdf_key(d.pop("signedPdfKey", UNSET))


        def _parse_variable_values(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        variable_values = _parse_variable_values(d.pop("variableValues", UNSET))


        _signing_deadline = d.pop("signingDeadline", UNSET)
        signing_deadline: datetime.datetime | Unset
        if isinstance(_signing_deadline,  Unset):
            signing_deadline = UNSET
        else:
            signing_deadline = datetime.datetime.fromisoformat(_signing_deadline)




        def _parse_sent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sent_at_type_0 = datetime.datetime.fromisoformat(data)



                return sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        sent_at = _parse_sent_at(d.pop("sentAt", UNSET))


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


        def _parse_expired_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expired_at_type_0 = datetime.datetime.fromisoformat(data)



                return expired_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expired_at = _parse_expired_at(d.pop("expiredAt", UNSET))


        def _parse_cancelled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_at_type_0 = datetime.datetime.fromisoformat(data)



                return cancelled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        cancelled_at = _parse_cancelled_at(d.pop("cancelledAt", UNSET))


        def _parse_cancellation_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancellation_reason = _parse_cancellation_reason(d.pop("cancellationReason", UNSET))


        def _parse_internal_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        internal_note = _parse_internal_note(d.pop("internalNote", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at,  Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)




        def _parse_signers(data: object) -> list[ContractSignerDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                signers_type_0 = []
                _signers_type_0 = data
                for signers_type_0_item_data in (_signers_type_0):
                    signers_type_0_item = ContractSignerDto.from_dict(signers_type_0_item_data)



                    signers_type_0.append(signers_type_0_item)

                return signers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContractSignerDto] | None | Unset, data)

        signers = _parse_signers(d.pop("signers", UNSET))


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


        contract_dto = cls(
            id=id,
            workspace_id=workspace_id,
            contract_number=contract_number,
            contract_type=contract_type,
            status=status,
            signing_method=signing_method,
            reference_type=reference_type,
            reference_id=reference_id,
            template_id=template_id,
            merged_pdf_key=merged_pdf_key,
            signed_pdf_key=signed_pdf_key,
            variable_values=variable_values,
            signing_deadline=signing_deadline,
            sent_at=sent_at,
            signed_at=signed_at,
            expired_at=expired_at,
            cancelled_at=cancelled_at,
            cancellation_reason=cancellation_reason,
            internal_note=internal_note,
            created_at=created_at,
            updated_at=updated_at,
            signers=signers,
            effective_date=effective_date,
            expiry_date=expiry_date,
        )

        return contract_dto

