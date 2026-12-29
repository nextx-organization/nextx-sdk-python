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
  from ..models.contract_item_request import ContractItemRequest
  from ..models.contracts_create_contract_request_custom_fields_type_0 import ContractsCreateContractRequestCustomFieldsType0
  from ..models.contracts_create_contract_request_sections_type_0 import ContractsCreateContractRequestSectionsType0





T = TypeVar("T", bound="ContractsCreateContractRequest")



@_attrs_define
class ContractsCreateContractRequest:
    

    name: None | str
    """ Tên """
    assignee_id: UUID
    """ Id người được giao """
    contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    effective_date: datetime.date | None | Unset = UNSET
    """ Ngày hiệu lực """
    expiry_date: datetime.date | None | Unset = UNSET
    """ Ngày hết hạn """
    opportunity_id: None | Unset | UUID = UNSET
    """ Id cơ hội bán hàng """
    discount_percent: float | None | Unset = UNSET
    """ Phần trăm giảm giá """
    discount_description: None | str | Unset = UNSET
    """ Nội dung giảm giá """
    vat_percent: float | None | Unset = UNSET
    """ Thuế suất GTGT, % """
    vat_included: bool | Unset = UNSET
    """ Giá đã gồm thuế GTGT """
    payment_method: None | str | Unset = UNSET
    """ Cách thanh toán """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    party_a_info: None | str | Unset = UNSET
    """ Thông tin bên A """
    party_b_info: None | str | Unset = UNSET
    """ Thông tin bên B """
    contract_terms: None | str | Unset = UNSET
    """ Điều khoản hợp đồng """
    payment_terms: None | str | Unset = UNSET
    """ Điều khoản thanh toán """
    warranty_terms: None | str | Unset = UNSET
    """ Điều khoản bảo hành """
    payment_schedule: None | str | Unset = UNSET
    """ Lịch thanh toán """
    items: list[ContractItemRequest] | None | Unset = UNSET
    """ Danh sách các dòng """
    parent_contract_id: None | Unset | UUID = UNSET
    """ Id hợp đồng gốc """
    relation_type: None | str | Unset = UNSET
    """ Quan hệ với hợp đồng gốc """
    partner_type: None | str | Unset = UNSET
    """ Loại đối tác """
    contract_date: datetime.date | None | Unset = UNSET
    """ Ngày ký hợp đồng """
    delivery_terms: None | str | Unset = UNSET
    """ Điều khoản giao hàng """
    gift_terms: None | str | Unset = UNSET
    """ Điều khoản quà tặng """
    code: None | str | Unset = UNSET
    """ Mã """
    discount_amount: float | None | Unset = UNSET
    """ Tiền giảm giá, VND """
    print_template_id: None | Unset | UUID = UNSET
    """ Id mẫu in """
    custom_fields: ContractsCreateContractRequestCustomFieldsType0 | None | Unset = UNSET
    """ Giá trị các trường tuỳ chỉnh, dạng mã trường và giá trị """
    sections: ContractsCreateContractRequestSectionsType0 | None | Unset = UNSET
    """ Các nhóm dòng """
    e_sign_method: None | str | Unset = UNSET
    """ Cách ký điện tử """
    e_sign_order_mode: None | str | Unset = UNSET
    """ Thứ tự ký điện tử """
    e_sign_profile_template_code: None | str | Unset = UNSET
    """ Mã mẫu hồ sơ ký """
    tao_to_mac_dinh: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_item_request import ContractItemRequest # noqa: PLC0415
        from ..models.contracts_create_contract_request_custom_fields_type_0 import ContractsCreateContractRequestCustomFieldsType0 # noqa: PLC0415
        from ..models.contracts_create_contract_request_sections_type_0 import ContractsCreateContractRequestSectionsType0 # noqa: PLC0415
        name: None | str
        name = self.name

        assignee_id = str(self.assignee_id)

        contact_id: None | str | Unset
        if isinstance(self.contact_id, Unset):
            contact_id = UNSET
        elif isinstance(self.contact_id, UUID):
            contact_id = str(self.contact_id)
        else:
            contact_id = self.contact_id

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

        opportunity_id: None | str | Unset
        if isinstance(self.opportunity_id, Unset):
            opportunity_id = UNSET
        elif isinstance(self.opportunity_id, UUID):
            opportunity_id = str(self.opportunity_id)
        else:
            opportunity_id = self.opportunity_id

        discount_percent: float | None | Unset
        if isinstance(self.discount_percent, Unset):
            discount_percent = UNSET
        else:
            discount_percent = self.discount_percent

        discount_description: None | str | Unset
        if isinstance(self.discount_description, Unset):
            discount_description = UNSET
        else:
            discount_description = self.discount_description

        vat_percent: float | None | Unset
        if isinstance(self.vat_percent, Unset):
            vat_percent = UNSET
        else:
            vat_percent = self.vat_percent

        vat_included = self.vat_included

        payment_method: None | str | Unset
        if isinstance(self.payment_method, Unset):
            payment_method = UNSET
        else:
            payment_method = self.payment_method

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        party_a_info: None | str | Unset
        if isinstance(self.party_a_info, Unset):
            party_a_info = UNSET
        else:
            party_a_info = self.party_a_info

        party_b_info: None | str | Unset
        if isinstance(self.party_b_info, Unset):
            party_b_info = UNSET
        else:
            party_b_info = self.party_b_info

        contract_terms: None | str | Unset
        if isinstance(self.contract_terms, Unset):
            contract_terms = UNSET
        else:
            contract_terms = self.contract_terms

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

        payment_schedule: None | str | Unset
        if isinstance(self.payment_schedule, Unset):
            payment_schedule = UNSET
        else:
            payment_schedule = self.payment_schedule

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

        parent_contract_id: None | str | Unset
        if isinstance(self.parent_contract_id, Unset):
            parent_contract_id = UNSET
        elif isinstance(self.parent_contract_id, UUID):
            parent_contract_id = str(self.parent_contract_id)
        else:
            parent_contract_id = self.parent_contract_id

        relation_type: None | str | Unset
        if isinstance(self.relation_type, Unset):
            relation_type = UNSET
        else:
            relation_type = self.relation_type

        partner_type: None | str | Unset
        if isinstance(self.partner_type, Unset):
            partner_type = UNSET
        else:
            partner_type = self.partner_type

        contract_date: None | str | Unset
        if isinstance(self.contract_date, Unset):
            contract_date = UNSET
        elif isinstance(self.contract_date, datetime.date):
            contract_date = self.contract_date.isoformat()
        else:
            contract_date = self.contract_date

        delivery_terms: None | str | Unset
        if isinstance(self.delivery_terms, Unset):
            delivery_terms = UNSET
        else:
            delivery_terms = self.delivery_terms

        gift_terms: None | str | Unset
        if isinstance(self.gift_terms, Unset):
            gift_terms = UNSET
        else:
            gift_terms = self.gift_terms

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        discount_amount: float | None | Unset
        if isinstance(self.discount_amount, Unset):
            discount_amount = UNSET
        else:
            discount_amount = self.discount_amount

        print_template_id: None | str | Unset
        if isinstance(self.print_template_id, Unset):
            print_template_id = UNSET
        elif isinstance(self.print_template_id, UUID):
            print_template_id = str(self.print_template_id)
        else:
            print_template_id = self.print_template_id

        custom_fields: dict[str, Any] | None | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        elif isinstance(self.custom_fields, ContractsCreateContractRequestCustomFieldsType0):
            custom_fields = self.custom_fields.to_dict()
        else:
            custom_fields = self.custom_fields

        sections: dict[str, Any] | None | Unset
        if isinstance(self.sections, Unset):
            sections = UNSET
        elif isinstance(self.sections, ContractsCreateContractRequestSectionsType0):
            sections = self.sections.to_dict()
        else:
            sections = self.sections

        e_sign_method: None | str | Unset
        if isinstance(self.e_sign_method, Unset):
            e_sign_method = UNSET
        else:
            e_sign_method = self.e_sign_method

        e_sign_order_mode: None | str | Unset
        if isinstance(self.e_sign_order_mode, Unset):
            e_sign_order_mode = UNSET
        else:
            e_sign_order_mode = self.e_sign_order_mode

        e_sign_profile_template_code: None | str | Unset
        if isinstance(self.e_sign_profile_template_code, Unset):
            e_sign_profile_template_code = UNSET
        else:
            e_sign_profile_template_code = self.e_sign_profile_template_code

        tao_to_mac_dinh = self.tao_to_mac_dinh


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "name": name,
            "assigneeId": assignee_id,
        })
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if effective_date is not UNSET:
            field_dict["effectiveDate"] = effective_date
        if expiry_date is not UNSET:
            field_dict["expiryDate"] = expiry_date
        if opportunity_id is not UNSET:
            field_dict["opportunityId"] = opportunity_id
        if discount_percent is not UNSET:
            field_dict["discountPercent"] = discount_percent
        if discount_description is not UNSET:
            field_dict["discountDescription"] = discount_description
        if vat_percent is not UNSET:
            field_dict["vatPercent"] = vat_percent
        if vat_included is not UNSET:
            field_dict["vatIncluded"] = vat_included
        if payment_method is not UNSET:
            field_dict["paymentMethod"] = payment_method
        if notes is not UNSET:
            field_dict["notes"] = notes
        if party_a_info is not UNSET:
            field_dict["partyAInfo"] = party_a_info
        if party_b_info is not UNSET:
            field_dict["partyBInfo"] = party_b_info
        if contract_terms is not UNSET:
            field_dict["contractTerms"] = contract_terms
        if payment_terms is not UNSET:
            field_dict["paymentTerms"] = payment_terms
        if warranty_terms is not UNSET:
            field_dict["warrantyTerms"] = warranty_terms
        if payment_schedule is not UNSET:
            field_dict["paymentSchedule"] = payment_schedule
        if items is not UNSET:
            field_dict["items"] = items
        if parent_contract_id is not UNSET:
            field_dict["parentContractId"] = parent_contract_id
        if relation_type is not UNSET:
            field_dict["relationType"] = relation_type
        if partner_type is not UNSET:
            field_dict["partnerType"] = partner_type
        if contract_date is not UNSET:
            field_dict["contractDate"] = contract_date
        if delivery_terms is not UNSET:
            field_dict["deliveryTerms"] = delivery_terms
        if gift_terms is not UNSET:
            field_dict["giftTerms"] = gift_terms
        if code is not UNSET:
            field_dict["code"] = code
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if print_template_id is not UNSET:
            field_dict["printTemplateId"] = print_template_id
        if custom_fields is not UNSET:
            field_dict["customFields"] = custom_fields
        if sections is not UNSET:
            field_dict["sections"] = sections
        if e_sign_method is not UNSET:
            field_dict["eSignMethod"] = e_sign_method
        if e_sign_order_mode is not UNSET:
            field_dict["eSignOrderMode"] = e_sign_order_mode
        if e_sign_profile_template_code is not UNSET:
            field_dict["eSignProfileTemplateCode"] = e_sign_profile_template_code
        if tao_to_mac_dinh is not UNSET:
            field_dict["taoToMacDinh"] = tao_to_mac_dinh

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_item_request import ContractItemRequest # noqa: PLC0415
        from ..models.contracts_create_contract_request_custom_fields_type_0 import ContractsCreateContractRequestCustomFieldsType0 # noqa: PLC0415
        from ..models.contracts_create_contract_request_sections_type_0 import ContractsCreateContractRequestSectionsType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        assignee_id = UUID(d.pop("assigneeId"))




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


        def _parse_discount_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount_percent = _parse_discount_percent(d.pop("discountPercent", UNSET))


        def _parse_discount_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discount_description = _parse_discount_description(d.pop("discountDescription", UNSET))


        def _parse_vat_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        vat_percent = _parse_vat_percent(d.pop("vatPercent", UNSET))


        vat_included = d.pop("vatIncluded", UNSET)

        def _parse_payment_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_method = _parse_payment_method(d.pop("paymentMethod", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_party_a_info(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        party_a_info = _parse_party_a_info(d.pop("partyAInfo", UNSET))


        def _parse_party_b_info(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        party_b_info = _parse_party_b_info(d.pop("partyBInfo", UNSET))


        def _parse_contract_terms(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_terms = _parse_contract_terms(d.pop("contractTerms", UNSET))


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


        def _parse_payment_schedule(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payment_schedule = _parse_payment_schedule(d.pop("paymentSchedule", UNSET))


        def _parse_items(data: object) -> list[ContractItemRequest] | None | Unset:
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
                    items_type_0_item = ContractItemRequest.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContractItemRequest] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        def _parse_parent_contract_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                parent_contract_id_type_0 = UUID(data)



                return parent_contract_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        parent_contract_id = _parse_parent_contract_id(d.pop("parentContractId", UNSET))


        def _parse_relation_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        relation_type = _parse_relation_type(d.pop("relationType", UNSET))


        def _parse_partner_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_type = _parse_partner_type(d.pop("partnerType", UNSET))


        def _parse_contract_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contract_date_type_0 = datetime.date.fromisoformat(data)



                return contract_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        contract_date = _parse_contract_date(d.pop("contractDate", UNSET))


        def _parse_delivery_terms(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery_terms = _parse_delivery_terms(d.pop("deliveryTerms", UNSET))


        def _parse_gift_terms(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gift_terms = _parse_gift_terms(d.pop("giftTerms", UNSET))


        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_discount_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount_amount = _parse_discount_amount(d.pop("discountAmount", UNSET))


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


        def _parse_custom_fields(data: object) -> ContractsCreateContractRequestCustomFieldsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_fields_type_0 = ContractsCreateContractRequestCustomFieldsType0.from_dict(data)



                return custom_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ContractsCreateContractRequestCustomFieldsType0 | None | Unset, data)

        custom_fields = _parse_custom_fields(d.pop("customFields", UNSET))


        def _parse_sections(data: object) -> ContractsCreateContractRequestSectionsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sections_type_0 = ContractsCreateContractRequestSectionsType0.from_dict(data)



                return sections_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ContractsCreateContractRequestSectionsType0 | None | Unset, data)

        sections = _parse_sections(d.pop("sections", UNSET))


        def _parse_e_sign_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        e_sign_method = _parse_e_sign_method(d.pop("eSignMethod", UNSET))


        def _parse_e_sign_order_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        e_sign_order_mode = _parse_e_sign_order_mode(d.pop("eSignOrderMode", UNSET))


        def _parse_e_sign_profile_template_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        e_sign_profile_template_code = _parse_e_sign_profile_template_code(d.pop("eSignProfileTemplateCode", UNSET))


        tao_to_mac_dinh = d.pop("taoToMacDinh", UNSET)

        contracts_create_contract_request = cls(
            name=name,
            assignee_id=assignee_id,
            contact_id=contact_id,
            effective_date=effective_date,
            expiry_date=expiry_date,
            opportunity_id=opportunity_id,
            discount_percent=discount_percent,
            discount_description=discount_description,
            vat_percent=vat_percent,
            vat_included=vat_included,
            payment_method=payment_method,
            notes=notes,
            party_a_info=party_a_info,
            party_b_info=party_b_info,
            contract_terms=contract_terms,
            payment_terms=payment_terms,
            warranty_terms=warranty_terms,
            payment_schedule=payment_schedule,
            items=items,
            parent_contract_id=parent_contract_id,
            relation_type=relation_type,
            partner_type=partner_type,
            contract_date=contract_date,
            delivery_terms=delivery_terms,
            gift_terms=gift_terms,
            code=code,
            discount_amount=discount_amount,
            print_template_id=print_template_id,
            custom_fields=custom_fields,
            sections=sections,
            e_sign_method=e_sign_method,
            e_sign_order_mode=e_sign_order_mode,
            e_sign_profile_template_code=e_sign_profile_template_code,
            tao_to_mac_dinh=tao_to_mac_dinh,
        )

        return contracts_create_contract_request

