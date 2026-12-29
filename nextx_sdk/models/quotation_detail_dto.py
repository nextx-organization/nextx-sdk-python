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
  from ..models.quotation_annual_summary import QuotationAnnualSummary
  from ..models.quotation_contract_dto import QuotationContractDto
  from ..models.quotation_item_dto import QuotationItemDto
  from ..models.quotation_section import QuotationSection
  from ..models.quotation_version_dto import QuotationVersionDto





T = TypeVar("T", bound="QuotationDetailDto")



@_attrs_define
class QuotationDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    title: None | str | Unset = UNSET
    """ Tiêu đề """
    contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    opportunity_id: None | Unset | UUID = UNSET
    """ Id cơ hội bán hàng """
    opportunity_title: None | str | Unset = UNSET
    """ Tên cơ hội """
    assignee_id: UUID | Unset = UNSET
    """ Id người được giao """
    assignee_name: None | str | Unset = UNSET
    """ Người phụ trách """
    valid_until: datetime.date | None | Unset = UNSET
    """ Có hiệu lực đến ngày """
    discount_type: None | str | Unset = UNSET
    """ Kiểu giảm giá: `PERCENT` theo %, `AMOUNT` theo số tiền """
    discount_value: float | None | Unset = UNSET
    """ Mức giảm, hiểu theo `discountType` """
    tax_rate: float | None | Unset = UNSET
    """ Thuế suất, % """
    subtotal: float | Unset = UNSET
    """ Tạm tính, VND """
    total: float | Unset = UNSET
    """ Tổng cộng """
    payment_terms: None | str | Unset = UNSET
    """ Điều khoản thanh toán """
    warranty_terms: None | str | Unset = UNSET
    """ Điều khoản bảo hành """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    items: list[QuotationItemDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    sent_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm gửi """
    accepted_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm chấp nhận """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    gift_terms: None | str | Unset = UNSET
    """ Điều khoản quà tặng """
    contracts: list[QuotationContractDto] | None | Unset = UNSET
    """ Các hợp đồng """
    version: int | Unset = UNSET
    """ Phiên bản """
    root_quotation_id: None | Unset | UUID = UNSET
    """ Id báo giá gốc """
    superseded_by_id: None | Unset | UUID = UNSET
    """ Id bản thay thế """
    versions: list[QuotationVersionDto] | None | Unset = UNSET
    """ Các phiên bản """
    contact_email: None | str | Unset = UNSET
    """ Email của khách """
    model_description: None | str | Unset = UNSET
    """ Mô tả mô hình triển khai của báo giá """
    sections: list[QuotationSection] | None | Unset = UNSET
    """ Các nhóm dòng """
    annual_summary: QuotationAnnualSummary | Unset = UNSET
    print_template_id: None | Unset | UUID = UNSET
    """ Id mẫu in """
    source_sheet_url: None | str | Unset = UNSET
    """ Đường dẫn bảng tính gốc """





    def to_dict(self) -> dict[str, Any]:
        from ..models.quotation_annual_summary import QuotationAnnualSummary # noqa: PLC0415
        from ..models.quotation_contract_dto import QuotationContractDto # noqa: PLC0415
        from ..models.quotation_item_dto import QuotationItemDto # noqa: PLC0415
        from ..models.quotation_section import QuotationSection # noqa: PLC0415
        from ..models.quotation_version_dto import QuotationVersionDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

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

        opportunity_id: None | str | Unset
        if isinstance(self.opportunity_id, Unset):
            opportunity_id = UNSET
        elif isinstance(self.opportunity_id, UUID):
            opportunity_id = str(self.opportunity_id)
        else:
            opportunity_id = self.opportunity_id

        opportunity_title: None | str | Unset
        if isinstance(self.opportunity_title, Unset):
            opportunity_title = UNSET
        else:
            opportunity_title = self.opportunity_title

        assignee_id: str | Unset = UNSET
        if not isinstance(self.assignee_id, Unset):
            assignee_id = str(self.assignee_id)

        assignee_name: None | str | Unset
        if isinstance(self.assignee_name, Unset):
            assignee_name = UNSET
        else:
            assignee_name = self.assignee_name

        valid_until: None | str | Unset
        if isinstance(self.valid_until, Unset):
            valid_until = UNSET
        elif isinstance(self.valid_until, datetime.date):
            valid_until = self.valid_until.isoformat()
        else:
            valid_until = self.valid_until

        discount_type: None | str | Unset
        if isinstance(self.discount_type, Unset):
            discount_type = UNSET
        else:
            discount_type = self.discount_type

        discount_value: float | None | Unset
        if isinstance(self.discount_value, Unset):
            discount_value = UNSET
        else:
            discount_value = self.discount_value

        tax_rate: float | None | Unset
        if isinstance(self.tax_rate, Unset):
            tax_rate = UNSET
        else:
            tax_rate = self.tax_rate

        subtotal = self.subtotal

        total = self.total

        payment_terms: None | str | Unset
        if isinstance(self.payment_terms, Unset):
            payment_terms = UNSET
        else:
            payment_terms = self.payment_terms

        warranty_terms: None | str | Unset
        if isinstance(self.warranty_terms, Unset):
            warranty_terms = UNSET
        else:
            warranty_terms = self.warranty_terms

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items

        sent_at: None | str | Unset
        if isinstance(self.sent_at, Unset):
            sent_at = UNSET
        elif isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at

        accepted_at: None | str | Unset
        if isinstance(self.accepted_at, Unset):
            accepted_at = UNSET
        elif isinstance(self.accepted_at, datetime.datetime):
            accepted_at = self.accepted_at.isoformat()
        else:
            accepted_at = self.accepted_at

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        gift_terms: None | str | Unset
        if isinstance(self.gift_terms, Unset):
            gift_terms = UNSET
        else:
            gift_terms = self.gift_terms

        contracts: list[dict[str, Any]] | None | Unset
        if isinstance(self.contracts, Unset):
            contracts = UNSET
        elif isinstance(self.contracts, list):
            contracts = []
            for contracts_type_0_item_data in self.contracts:
                contracts_type_0_item = contracts_type_0_item_data.to_dict()
                contracts.append(contracts_type_0_item)


        else:
            contracts = self.contracts

        version = self.version

        root_quotation_id: None | str | Unset
        if isinstance(self.root_quotation_id, Unset):
            root_quotation_id = UNSET
        elif isinstance(self.root_quotation_id, UUID):
            root_quotation_id = str(self.root_quotation_id)
        else:
            root_quotation_id = self.root_quotation_id

        superseded_by_id: None | str | Unset
        if isinstance(self.superseded_by_id, Unset):
            superseded_by_id = UNSET
        elif isinstance(self.superseded_by_id, UUID):
            superseded_by_id = str(self.superseded_by_id)
        else:
            superseded_by_id = self.superseded_by_id

        versions: list[dict[str, Any]] | None | Unset
        if isinstance(self.versions, Unset):
            versions = UNSET
        elif isinstance(self.versions, list):
            versions = []
            for versions_type_0_item_data in self.versions:
                versions_type_0_item = versions_type_0_item_data.to_dict()
                versions.append(versions_type_0_item)


        else:
            versions = self.versions

        contact_email: None | str | Unset
        if isinstance(self.contact_email, Unset):
            contact_email = UNSET
        else:
            contact_email = self.contact_email

        model_description: None | str | Unset
        if isinstance(self.model_description, Unset):
            model_description = UNSET
        else:
            model_description = self.model_description

        sections: list[dict[str, Any]] | None | Unset
        if isinstance(self.sections, Unset):
            sections = UNSET
        elif isinstance(self.sections, list):
            sections = []
            for sections_type_0_item_data in self.sections:
                sections_type_0_item = sections_type_0_item_data.to_dict()
                sections.append(sections_type_0_item)


        else:
            sections = self.sections

        annual_summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.annual_summary, Unset):
            annual_summary = self.annual_summary.to_dict()

        print_template_id: None | str | Unset
        if isinstance(self.print_template_id, Unset):
            print_template_id = UNSET
        elif isinstance(self.print_template_id, UUID):
            print_template_id = str(self.print_template_id)
        else:
            print_template_id = self.print_template_id

        source_sheet_url: None | str | Unset
        if isinstance(self.source_sheet_url, Unset):
            source_sheet_url = UNSET
        else:
            source_sheet_url = self.source_sheet_url


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if title is not UNSET:
            field_dict["title"] = title
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if opportunity_id is not UNSET:
            field_dict["opportunityId"] = opportunity_id
        if opportunity_title is not UNSET:
            field_dict["opportunityTitle"] = opportunity_title
        if assignee_id is not UNSET:
            field_dict["assigneeId"] = assignee_id
        if assignee_name is not UNSET:
            field_dict["assigneeName"] = assignee_name
        if valid_until is not UNSET:
            field_dict["validUntil"] = valid_until
        if discount_type is not UNSET:
            field_dict["discountType"] = discount_type
        if discount_value is not UNSET:
            field_dict["discountValue"] = discount_value
        if tax_rate is not UNSET:
            field_dict["taxRate"] = tax_rate
        if subtotal is not UNSET:
            field_dict["subtotal"] = subtotal
        if total is not UNSET:
            field_dict["total"] = total
        if payment_terms is not UNSET:
            field_dict["paymentTerms"] = payment_terms
        if warranty_terms is not UNSET:
            field_dict["warrantyTerms"] = warranty_terms
        if notes is not UNSET:
            field_dict["notes"] = notes
        if status is not UNSET:
            field_dict["status"] = status
        if items is not UNSET:
            field_dict["items"] = items
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at
        if accepted_at is not UNSET:
            field_dict["acceptedAt"] = accepted_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if gift_terms is not UNSET:
            field_dict["giftTerms"] = gift_terms
        if contracts is not UNSET:
            field_dict["contracts"] = contracts
        if version is not UNSET:
            field_dict["version"] = version
        if root_quotation_id is not UNSET:
            field_dict["rootQuotationId"] = root_quotation_id
        if superseded_by_id is not UNSET:
            field_dict["supersededById"] = superseded_by_id
        if versions is not UNSET:
            field_dict["versions"] = versions
        if contact_email is not UNSET:
            field_dict["contactEmail"] = contact_email
        if model_description is not UNSET:
            field_dict["modelDescription"] = model_description
        if sections is not UNSET:
            field_dict["sections"] = sections
        if annual_summary is not UNSET:
            field_dict["annualSummary"] = annual_summary
        if print_template_id is not UNSET:
            field_dict["printTemplateId"] = print_template_id
        if source_sheet_url is not UNSET:
            field_dict["sourceSheetUrl"] = source_sheet_url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.quotation_annual_summary import QuotationAnnualSummary # noqa: PLC0415
        from ..models.quotation_contract_dto import QuotationContractDto # noqa: PLC0415
        from ..models.quotation_item_dto import QuotationItemDto # noqa: PLC0415
        from ..models.quotation_section import QuotationSection # noqa: PLC0415
        from ..models.quotation_version_dto import QuotationVersionDto # noqa: PLC0415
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


        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))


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


        def _parse_opportunity_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                opportunity_id_type_0 = UUID(data)



                return opportunity_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        opportunity_id = _parse_opportunity_id(d.pop("opportunityId", UNSET))


        def _parse_opportunity_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        opportunity_title = _parse_opportunity_title(d.pop("opportunityTitle", UNSET))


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


        def _parse_valid_until(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                valid_until_type_0 = datetime.date.fromisoformat(data)



                return valid_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        valid_until = _parse_valid_until(d.pop("validUntil", UNSET))


        def _parse_discount_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discount_type = _parse_discount_type(d.pop("discountType", UNSET))


        def _parse_discount_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount_value = _parse_discount_value(d.pop("discountValue", UNSET))


        def _parse_tax_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        tax_rate = _parse_tax_rate(d.pop("taxRate", UNSET))


        subtotal = d.pop("subtotal", UNSET)

        total = d.pop("total", UNSET)

        def _parse_payment_terms(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_terms = _parse_payment_terms(d.pop("paymentTerms", UNSET))


        def _parse_warranty_terms(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        warranty_terms = _parse_warranty_terms(d.pop("warrantyTerms", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_items(data: object) -> list[QuotationItemDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = QuotationItemDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QuotationItemDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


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


        def _parse_accepted_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                accepted_at_type_0 = datetime.datetime.fromisoformat(data)



                return accepted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        accepted_at = _parse_accepted_at(d.pop("acceptedAt", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_gift_terms(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gift_terms = _parse_gift_terms(d.pop("giftTerms", UNSET))


        def _parse_contracts(data: object) -> list[QuotationContractDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                contracts_type_0 = []
                _contracts_type_0 = data
                for contracts_type_0_item_data in (_contracts_type_0):
                    contracts_type_0_item = QuotationContractDto.from_dict(contracts_type_0_item_data)



                    contracts_type_0.append(contracts_type_0_item)

                return contracts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QuotationContractDto] | None | Unset, data)

        contracts = _parse_contracts(d.pop("contracts", UNSET))


        version = d.pop("version", UNSET)

        def _parse_root_quotation_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                root_quotation_id_type_0 = UUID(data)



                return root_quotation_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        root_quotation_id = _parse_root_quotation_id(d.pop("rootQuotationId", UNSET))


        def _parse_superseded_by_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                superseded_by_id_type_0 = UUID(data)



                return superseded_by_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        superseded_by_id = _parse_superseded_by_id(d.pop("supersededById", UNSET))


        def _parse_versions(data: object) -> list[QuotationVersionDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                versions_type_0 = []
                _versions_type_0 = data
                for versions_type_0_item_data in (_versions_type_0):
                    versions_type_0_item = QuotationVersionDto.from_dict(versions_type_0_item_data)



                    versions_type_0.append(versions_type_0_item)

                return versions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QuotationVersionDto] | None | Unset, data)

        versions = _parse_versions(d.pop("versions", UNSET))


        def _parse_contact_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_email = _parse_contact_email(d.pop("contactEmail", UNSET))


        def _parse_model_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model_description = _parse_model_description(d.pop("modelDescription", UNSET))


        def _parse_sections(data: object) -> list[QuotationSection] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sections_type_0 = []
                _sections_type_0 = data
                for sections_type_0_item_data in (_sections_type_0):
                    sections_type_0_item = QuotationSection.from_dict(sections_type_0_item_data)



                    sections_type_0.append(sections_type_0_item)

                return sections_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QuotationSection] | None | Unset, data)

        sections = _parse_sections(d.pop("sections", UNSET))


        _annual_summary = d.pop("annualSummary", UNSET)
        annual_summary: QuotationAnnualSummary | Unset
        if isinstance(_annual_summary,  Unset):
            annual_summary = UNSET
        else:
            annual_summary = QuotationAnnualSummary.from_dict(_annual_summary)




        def _parse_print_template_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                print_template_id_type_0 = UUID(data)



                return print_template_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        print_template_id = _parse_print_template_id(d.pop("printTemplateId", UNSET))


        def _parse_source_sheet_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_sheet_url = _parse_source_sheet_url(d.pop("sourceSheetUrl", UNSET))


        quotation_detail_dto = cls(
            id=id,
            code=code,
            title=title,
            contact_id=contact_id,
            contact_name=contact_name,
            opportunity_id=opportunity_id,
            opportunity_title=opportunity_title,
            assignee_id=assignee_id,
            assignee_name=assignee_name,
            valid_until=valid_until,
            discount_type=discount_type,
            discount_value=discount_value,
            tax_rate=tax_rate,
            subtotal=subtotal,
            total=total,
            payment_terms=payment_terms,
            warranty_terms=warranty_terms,
            notes=notes,
            status=status,
            items=items,
            sent_at=sent_at,
            accepted_at=accepted_at,
            created_at=created_at,
            gift_terms=gift_terms,
            contracts=contracts,
            version=version,
            root_quotation_id=root_quotation_id,
            superseded_by_id=superseded_by_id,
            versions=versions,
            contact_email=contact_email,
            model_description=model_description,
            sections=sections,
            annual_summary=annual_summary,
            print_template_id=print_template_id,
            source_sheet_url=source_sheet_url,
        )

        return quotation_detail_dto

