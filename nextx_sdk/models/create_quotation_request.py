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
  from ..models.quotation_item_request import QuotationItemRequest
  from ..models.quotation_section import QuotationSection





T = TypeVar("T", bound="CreateQuotationRequest")



@_attrs_define
class CreateQuotationRequest:
    

    title: None | str
    """ Tiêu đề """
    assignee_id: UUID
    """ Id người được giao """
    items: list[QuotationItemRequest] | None
    """ Danh sách các dòng """
    contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    opportunity_id: None | Unset | UUID = UNSET
    """ Id cơ hội bán hàng """
    valid_until: datetime.date | None | Unset = UNSET
    """ Có hiệu lực đến ngày """
    discount_type: None | str | Unset = UNSET
    """ Kiểu giảm giá: `PERCENT` theo %, `AMOUNT` theo số tiền """
    discount_value: float | None | Unset = UNSET
    """ Mức giảm, hiểu theo `discountType` """
    tax_rate: float | None | Unset = UNSET
    """ Thuế suất, % """
    payment_terms: None | str | Unset = UNSET
    """ Điều khoản thanh toán """
    warranty_terms: None | str | Unset = UNSET
    """ Điều khoản bảo hành """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    gift_terms: None | str | Unset = UNSET
    """ Điều khoản quà tặng """
    model_description: None | str | Unset = UNSET
    """ Mô tả mô hình triển khai của báo giá """
    sections: list[QuotationSection] | None | Unset = UNSET
    """ Các nhóm dòng """
    print_template_id: None | Unset | UUID = UNSET
    """ Id mẫu in """
    clear_print_template: bool | Unset = UNSET
    """ `true` để bỏ mẫu in đã chọn """
    source_sheet_url: None | str | Unset = UNSET
    """ Đường dẫn bảng tính gốc """





    def to_dict(self) -> dict[str, Any]:
        from ..models.quotation_item_request import QuotationItemRequest # noqa: PLC0415
        from ..models.quotation_section import QuotationSection # noqa: PLC0415
        title: None | str
        title = self.title

        assignee_id = str(self.assignee_id)

        items: list[dict[str, Any]] | None
        if isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items

        contact_id: None | str | Unset
        if isinstance(self.contact_id, Unset):
            contact_id = UNSET
        elif isinstance(self.contact_id, UUID):
            contact_id = str(self.contact_id)
        else:
            contact_id = self.contact_id

        opportunity_id: None | str | Unset
        if isinstance(self.opportunity_id, Unset):
            opportunity_id = UNSET
        elif isinstance(self.opportunity_id, UUID):
            opportunity_id = str(self.opportunity_id)
        else:
            opportunity_id = self.opportunity_id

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

        gift_terms: None | str | Unset
        if isinstance(self.gift_terms, Unset):
            gift_terms = UNSET
        else:
            gift_terms = self.gift_terms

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

        print_template_id: None | str | Unset
        if isinstance(self.print_template_id, Unset):
            print_template_id = UNSET
        elif isinstance(self.print_template_id, UUID):
            print_template_id = str(self.print_template_id)
        else:
            print_template_id = self.print_template_id

        clear_print_template = self.clear_print_template

        source_sheet_url: None | str | Unset
        if isinstance(self.source_sheet_url, Unset):
            source_sheet_url = UNSET
        else:
            source_sheet_url = self.source_sheet_url


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "title": title,
            "assigneeId": assignee_id,
            "items": items,
        })
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if opportunity_id is not UNSET:
            field_dict["opportunityId"] = opportunity_id
        if valid_until is not UNSET:
            field_dict["validUntil"] = valid_until
        if discount_type is not UNSET:
            field_dict["discountType"] = discount_type
        if discount_value is not UNSET:
            field_dict["discountValue"] = discount_value
        if tax_rate is not UNSET:
            field_dict["taxRate"] = tax_rate
        if payment_terms is not UNSET:
            field_dict["paymentTerms"] = payment_terms
        if warranty_terms is not UNSET:
            field_dict["warrantyTerms"] = warranty_terms
        if notes is not UNSET:
            field_dict["notes"] = notes
        if gift_terms is not UNSET:
            field_dict["giftTerms"] = gift_terms
        if model_description is not UNSET:
            field_dict["modelDescription"] = model_description
        if sections is not UNSET:
            field_dict["sections"] = sections
        if print_template_id is not UNSET:
            field_dict["printTemplateId"] = print_template_id
        if clear_print_template is not UNSET:
            field_dict["clearPrintTemplate"] = clear_print_template
        if source_sheet_url is not UNSET:
            field_dict["sourceSheetUrl"] = source_sheet_url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.quotation_item_request import QuotationItemRequest # noqa: PLC0415
        from ..models.quotation_section import QuotationSection # noqa: PLC0415
        d = dict(src_dict)
        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))


        assignee_id = UUID(d.pop("assigneeId"))




        def _parse_items(data: object) -> list[QuotationItemRequest] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = QuotationItemRequest.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QuotationItemRequest] | None, data)

        items = _parse_items(d.pop("items"))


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


        def _parse_gift_terms(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gift_terms = _parse_gift_terms(d.pop("giftTerms", UNSET))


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


        clear_print_template = d.pop("clearPrintTemplate", UNSET)

        def _parse_source_sheet_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_sheet_url = _parse_source_sheet_url(d.pop("sourceSheetUrl", UNSET))


        create_quotation_request = cls(
            title=title,
            assignee_id=assignee_id,
            items=items,
            contact_id=contact_id,
            opportunity_id=opportunity_id,
            valid_until=valid_until,
            discount_type=discount_type,
            discount_value=discount_value,
            tax_rate=tax_rate,
            payment_terms=payment_terms,
            warranty_terms=warranty_terms,
            notes=notes,
            gift_terms=gift_terms,
            model_description=model_description,
            sections=sections,
            print_template_id=print_template_id,
            clear_print_template=clear_print_template,
            source_sheet_url=source_sheet_url,
        )

        return create_quotation_request

