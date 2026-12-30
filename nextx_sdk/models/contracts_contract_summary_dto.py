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

if TYPE_CHECKING:
  from ..models.contracts_contract_summary_dto_blocked_reasons_type_0 import ContractsContractSummaryDtoBlockedReasonsType0





T = TypeVar("T", bound="ContractsContractSummaryDto")



@_attrs_define
class ContractsContractSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    assignee_id: UUID | Unset = UNSET
    """ Id người được giao """
    assignee_name: None | str | Unset = UNSET
    """ Người phụ trách """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    total_value: float | Unset = UNSET
    """ Tổng giá trị, VND """
    total_with_vat: float | Unset = UNSET
    """ Tổng gồm thuế, VND """
    effective_date: datetime.date | None | Unset = UNSET
    """ Ngày hiệu lực """
    expiry_date: datetime.date | None | Unset = UNSET
    """ Ngày hết hạn """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    converted_order_code: None | str | Unset = UNSET
    """ Mã đơn đã tạo từ đây """
    converted_order_id: None | Unset | UUID = UNSET
    """ Id đơn đã tạo từ đây """
    e_sign_status: None | str | Unset = UNSET
    """ Trạng thái ký điện tử """
    e_sign_method: None | str | Unset = UNSET
    """ Cách ký điện tử """
    e_sign_deadline: datetime.datetime | None | Unset = UNSET
    """ Hạn ký điện tử """
    allowed_actions: list[str] | None | Unset = UNSET
    """ Các thao tác được phép """
    blocked_reasons: ContractsContractSummaryDtoBlockedReasonsType0 | None | Unset = UNSET
    """ Lý do bị chặn """
    print_template_name: None | str | Unset = UNSET
    """ Tên mẫu in """
    our_signer_name: None | str | Unset = UNSET
    """ Người ký bên mình """
    customer_signer_name: None | str | Unset = UNSET
    """ Người ký bên khách """
    document_count: int | Unset = UNSET
    """ Số tệp """
    follows_contact_assignee_id: None | Unset | UUID = UNSET
    """ Id người phụ trách lấy theo khách """
    follows_contact_assignee_name: None | str | Unset = UNSET
    """ Người phụ trách lấy theo khách """





    def to_dict(self) -> dict[str, Any]:
        from ..models.contracts_contract_summary_dto_blocked_reasons_type_0 import ContractsContractSummaryDtoBlockedReasonsType0 # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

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

        assignee_id: str | Unset = UNSET
        if not isinstance(self.assignee_id, Unset):
            assignee_id = str(self.assignee_id)

        assignee_name: None | str | Unset
        if isinstance(self.assignee_name, Unset):
            assignee_name = UNSET
        else:
            assignee_name = self.assignee_name

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        total_value = self.total_value

        total_with_vat = self.total_with_vat

        effective_date: None | str | Unset
        if isinstance(self.effective_date, Unset):
            effective_date = UNSET
        elif isinstance(self.effective_date, datetime.date):
            effective_date = self.effective_date.isoformat()
        else:
            effective_date = self.effective_date

        expiry_date: None | str | Unset
        if isinstance(self.expiry_date, Unset):
            expiry_date = UNSET
        elif isinstance(self.expiry_date, datetime.date):
            expiry_date = self.expiry_date.isoformat()
        else:
            expiry_date = self.expiry_date

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        converted_order_code: None | str | Unset
        if isinstance(self.converted_order_code, Unset):
            converted_order_code = UNSET
        else:
            converted_order_code = self.converted_order_code

        converted_order_id: None | str | Unset
        if isinstance(self.converted_order_id, Unset):
            converted_order_id = UNSET
        elif isinstance(self.converted_order_id, UUID):
            converted_order_id = str(self.converted_order_id)
        else:
            converted_order_id = self.converted_order_id

        e_sign_status: None | str | Unset
        if isinstance(self.e_sign_status, Unset):
            e_sign_status = UNSET
        else:
            e_sign_status = self.e_sign_status

        e_sign_method: None | str | Unset
        if isinstance(self.e_sign_method, Unset):
            e_sign_method = UNSET
        else:
            e_sign_method = self.e_sign_method

        e_sign_deadline: None | str | Unset
        if isinstance(self.e_sign_deadline, Unset):
            e_sign_deadline = UNSET
        elif isinstance(self.e_sign_deadline, datetime.datetime):
            e_sign_deadline = self.e_sign_deadline.isoformat()
        else:
            e_sign_deadline = self.e_sign_deadline

        allowed_actions: list[str] | None | Unset
        if isinstance(self.allowed_actions, Unset):
            allowed_actions = UNSET
        elif isinstance(self.allowed_actions, list):
            allowed_actions = self.allowed_actions


        else:
            allowed_actions = self.allowed_actions

        blocked_reasons: dict[str, Any] | None | Unset
        if isinstance(self.blocked_reasons, Unset):
            blocked_reasons = UNSET
        elif isinstance(self.blocked_reasons, ContractsContractSummaryDtoBlockedReasonsType0):
            blocked_reasons = self.blocked_reasons.to_dict()
        else:
            blocked_reasons = self.blocked_reasons

        print_template_name: None | str | Unset
        if isinstance(self.print_template_name, Unset):
            print_template_name = UNSET
        else:
            print_template_name = self.print_template_name

        our_signer_name: None | str | Unset
        if isinstance(self.our_signer_name, Unset):
            our_signer_name = UNSET
        else:
            our_signer_name = self.our_signer_name

        customer_signer_name: None | str | Unset
        if isinstance(self.customer_signer_name, Unset):
            customer_signer_name = UNSET
        else:
            customer_signer_name = self.customer_signer_name

        document_count = self.document_count

        follows_contact_assignee_id: None | str | Unset
        if isinstance(self.follows_contact_assignee_id, Unset):
            follows_contact_assignee_id = UNSET
        elif isinstance(self.follows_contact_assignee_id, UUID):
            follows_contact_assignee_id = str(self.follows_contact_assignee_id)
        else:
            follows_contact_assignee_id = self.follows_contact_assignee_id

        follows_contact_assignee_name: None | str | Unset
        if isinstance(self.follows_contact_assignee_name, Unset):
            follows_contact_assignee_name = UNSET
        else:
            follows_contact_assignee_name = self.follows_contact_assignee_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if assignee_id is not UNSET:
            field_dict["assigneeId"] = assignee_id
        if assignee_name is not UNSET:
            field_dict["assigneeName"] = assignee_name
        if status is not UNSET:
            field_dict["status"] = status
        if total_value is not UNSET:
            field_dict["totalValue"] = total_value
        if total_with_vat is not UNSET:
            field_dict["totalWithVat"] = total_with_vat
        if effective_date is not UNSET:
            field_dict["effectiveDate"] = effective_date
        if expiry_date is not UNSET:
            field_dict["expiryDate"] = expiry_date
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if converted_order_code is not UNSET:
            field_dict["convertedOrderCode"] = converted_order_code
        if converted_order_id is not UNSET:
            field_dict["convertedOrderId"] = converted_order_id
        if e_sign_status is not UNSET:
            field_dict["eSignStatus"] = e_sign_status
        if e_sign_method is not UNSET:
            field_dict["eSignMethod"] = e_sign_method
        if e_sign_deadline is not UNSET:
            field_dict["eSignDeadline"] = e_sign_deadline
        if allowed_actions is not UNSET:
            field_dict["allowedActions"] = allowed_actions
        if blocked_reasons is not UNSET:
            field_dict["blockedReasons"] = blocked_reasons
        if print_template_name is not UNSET:
            field_dict["printTemplateName"] = print_template_name
        if our_signer_name is not UNSET:
            field_dict["ourSignerName"] = our_signer_name
        if customer_signer_name is not UNSET:
            field_dict["customerSignerName"] = customer_signer_name
        if document_count is not UNSET:
            field_dict["documentCount"] = document_count
        if follows_contact_assignee_id is not UNSET:
            field_dict["followsContactAssigneeId"] = follows_contact_assignee_id
        if follows_contact_assignee_name is not UNSET:
            field_dict["followsContactAssigneeName"] = follows_contact_assignee_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contracts_contract_summary_dto_blocked_reasons_type_0 import ContractsContractSummaryDtoBlockedReasonsType0 # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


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


        _assignee_id = d.pop("assigneeId", UNSET)
        assignee_id: UUID | Unset
        if isinstance(_assignee_id,  Unset):
            assignee_id = UNSET
        else:
            assignee_id = UUID(_assignee_id)




        def _parse_assignee_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assignee_name = _parse_assignee_name(d.pop("assigneeName", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        total_value = d.pop("totalValue", UNSET)

        total_with_vat = d.pop("totalWithVat", UNSET)

        def _parse_effective_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                effective_date_type_0 = datetime.date.fromisoformat(data)



                return effective_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        effective_date = _parse_effective_date(d.pop("effectiveDate", UNSET))


        def _parse_expiry_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expiry_date_type_0 = datetime.date.fromisoformat(data)



                return expiry_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        expiry_date = _parse_expiry_date(d.pop("expiryDate", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_converted_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        converted_order_code = _parse_converted_order_code(d.pop("convertedOrderCode", UNSET))


        def _parse_converted_order_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                converted_order_id_type_0 = UUID(data)



                return converted_order_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        converted_order_id = _parse_converted_order_id(d.pop("convertedOrderId", UNSET))


        def _parse_e_sign_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        e_sign_status = _parse_e_sign_status(d.pop("eSignStatus", UNSET))


        def _parse_e_sign_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        e_sign_method = _parse_e_sign_method(d.pop("eSignMethod", UNSET))


        def _parse_e_sign_deadline(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                e_sign_deadline_type_0 = datetime.datetime.fromisoformat(data)



                return e_sign_deadline_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        e_sign_deadline = _parse_e_sign_deadline(d.pop("eSignDeadline", UNSET))


        def _parse_allowed_actions(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_actions_type_0 = cast(list[str], data)

                return allowed_actions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        allowed_actions = _parse_allowed_actions(d.pop("allowedActions", UNSET))


        def _parse_blocked_reasons(data: object) -> ContractsContractSummaryDtoBlockedReasonsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                blocked_reasons_type_0 = ContractsContractSummaryDtoBlockedReasonsType0.from_dict(data)



                return blocked_reasons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ContractsContractSummaryDtoBlockedReasonsType0 | None | Unset, data)

        blocked_reasons = _parse_blocked_reasons(d.pop("blockedReasons", UNSET))


        def _parse_print_template_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        print_template_name = _parse_print_template_name(d.pop("printTemplateName", UNSET))


        def _parse_our_signer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        our_signer_name = _parse_our_signer_name(d.pop("ourSignerName", UNSET))


        def _parse_customer_signer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_signer_name = _parse_customer_signer_name(d.pop("customerSignerName", UNSET))


        document_count = d.pop("documentCount", UNSET)

        def _parse_follows_contact_assignee_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                follows_contact_assignee_id_type_0 = UUID(data)



                return follows_contact_assignee_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        follows_contact_assignee_id = _parse_follows_contact_assignee_id(d.pop("followsContactAssigneeId", UNSET))


        def _parse_follows_contact_assignee_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        follows_contact_assignee_name = _parse_follows_contact_assignee_name(d.pop("followsContactAssigneeName", UNSET))


        contracts_contract_summary_dto = cls(
            id=id,
            code=code,
            name=name,
            contact_id=contact_id,
            contact_name=contact_name,
            assignee_id=assignee_id,
            assignee_name=assignee_name,
            status=status,
            total_value=total_value,
            total_with_vat=total_with_vat,
            effective_date=effective_date,
            expiry_date=expiry_date,
            created_at=created_at,
            converted_order_code=converted_order_code,
            converted_order_id=converted_order_id,
            e_sign_status=e_sign_status,
            e_sign_method=e_sign_method,
            e_sign_deadline=e_sign_deadline,
            allowed_actions=allowed_actions,
            blocked_reasons=blocked_reasons,
            print_template_name=print_template_name,
            our_signer_name=our_signer_name,
            customer_signer_name=customer_signer_name,
            document_count=document_count,
            follows_contact_assignee_id=follows_contact_assignee_id,
            follows_contact_assignee_name=follows_contact_assignee_name,
        )

        return contracts_contract_summary_dto

