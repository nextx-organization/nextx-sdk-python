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
  from ..models.contract_credit_share_dto import ContractCreditShareDto
  from ..models.contract_detail_dto_blocked_reasons_type_0 import ContractDetailDtoBlockedReasonsType0
  from ..models.contract_detail_dto_custom_fields_type_0 import ContractDetailDtoCustomFieldsType0
  from ..models.contract_detail_dto_sections_type_0 import ContractDetailDtoSectionsType0
  from ..models.contract_item_dto import ContractItemDto
  from ..models.contract_related_dto import ContractRelatedDto





T = TypeVar("T", bound="ContractDetailDto")



@_attrs_define
class ContractDetailDto:
    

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
    opportunity_id: None | Unset | UUID = UNSET
    """ Id cơ hội bán hàng """
    opportunity_name: None | str | Unset = UNSET
    """ Tên cơ hội """
    effective_date: datetime.date | None | Unset = UNSET
    """ Ngày hiệu lực """
    expiry_date: datetime.date | None | Unset = UNSET
    """ Ngày hết hạn """
    assignee_id: UUID | Unset = UNSET
    """ Id người được giao """
    assignee_name: None | str | Unset = UNSET
    """ Người phụ trách """
    total_value: float | Unset = UNSET
    """ Tổng giá trị, VND """
    discount_percent: float | None | Unset = UNSET
    """ Phần trăm giảm giá """
    discount_amount: float | Unset = UNSET
    """ Tiền giảm giá, VND """
    discount_description: None | str | Unset = UNSET
    """ Nội dung giảm giá """
    vat_percent: float | None | Unset = UNSET
    """ Thuế suất GTGT, % """
    vat_included: bool | Unset = UNSET
    """ Giá đã gồm thuế GTGT """
    vat_amount: float | Unset = UNSET
    """ Tiền thuế GTGT, VND """
    total_with_vat: float | Unset = UNSET
    """ Tổng gồm thuế, VND """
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
    file_keys: list[str] | None | Unset = UNSET
    """ Khoá các tệp """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    items: list[ContractItemDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    e_sign_status: None | str | Unset = UNSET
    """ Trạng thái ký điện tử """
    e_sign_contract_id: None | Unset | UUID = UNSET
    """ Id hồ sơ ký điện tử """
    e_sign_sent_at: datetime.datetime | None | Unset = UNSET
    """ Gửi ký lúc """
    e_sign_signed_at: datetime.datetime | None | Unset = UNSET
    """ Ký xong lúc """
    parent_contract_id: None | Unset | UUID = UNSET
    """ Id hợp đồng gốc """
    parent_contract_code: None | str | Unset = UNSET
    """ Mã hợp đồng gốc """
    relation_type: None | str | Unset = UNSET
    """ Quan hệ với hợp đồng gốc """
    related_contracts: list[ContractRelatedDto] | None | Unset = UNSET
    """ Các hợp đồng liên quan """
    partner_type: None | str | Unset = UNSET
    """ Loại đối tác """
    contract_date: datetime.date | None | Unset = UNSET
    """ Ngày ký hợp đồng """
    delivery_terms: None | str | Unset = UNSET
    """ Điều khoản giao hàng """
    gift_terms: None | str | Unset = UNSET
    """ Điều khoản quà tặng """
    quotation_id: None | Unset | UUID = UNSET
    """ Id báo giá """
    quotation_code: None | str | Unset = UNSET
    """ Mã báo giá """
    content_html: None | str | Unset = UNSET
    """ Nội dung HTML """
    custom_fields: ContractDetailDtoCustomFieldsType0 | None | Unset = UNSET
    """ Giá trị các trường tuỳ chỉnh, dạng mã trường và giá trị """
    sections: ContractDetailDtoSectionsType0 | None | Unset = UNSET
    """ Các nhóm dòng """
    e_sign_deadline: datetime.datetime | None | Unset = UNSET
    """ Hạn ký điện tử """
    print_template_id: None | Unset | UUID = UNSET
    """ Id mẫu in """
    print_template_name: None | str | Unset = UNSET
    """ Tên mẫu in """
    print_template_has_sign_anchors: bool | Unset = UNSET
    """ Mẫu in có sẵn ô ký """
    allowed_actions: list[str] | None | Unset = UNSET
    """ Các thao tác được phép """
    blocked_reasons: ContractDetailDtoBlockedReasonsType0 | None | Unset = UNSET
    """ Lý do bị chặn """
    e_sign_order_mode: None | str | Unset = UNSET
    """ Thứ tự ký điện tử """
    e_sign_method: None | str | Unset = UNSET
    """ Cách ký điện tử """
    auto_activate_attempted_at: datetime.datetime | None | Unset = UNSET
    """ Tự kích hoạt lần cuối lúc """
    auto_activate_error_code: None | str | Unset = UNSET
    """ Mã lỗi tự kích hoạt """
    auto_activate_error: None | str | Unset = UNSET
    """ Lỗi tự kích hoạt """
    auto_activate_snapshot: None | str | Unset = UNSET
    activated_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm kích hoạt """
    credited_user_id: None | Unset | UUID = UNSET
    """ Id người được tính doanh số """
    credited_user_name: None | str | Unset = UNSET
    """ Người được tính doanh số """
    credit_splits: list[ContractCreditShareDto] | None | Unset = UNSET
    """ Chia doanh số cho từng người """
    bundle_contract_id: None | Unset | UUID = UNSET
    """ Id hợp đồng trọn gói """
    bundle_contract_code: None | str | Unset = UNSET
    """ Mã hợp đồng trọn gói """
    bundle_contract_name: None | str | Unset = UNSET
    """ Tên hợp đồng trọn gói """
    follows_contact_assignee_id: None | Unset | UUID = UNSET
    """ Id người phụ trách lấy theo khách """
    follows_contact_assignee_name: None | str | Unset = UNSET
    """ Người phụ trách lấy theo khách """





    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_credit_share_dto import ContractCreditShareDto # noqa: PLC0415
        from ..models.contract_detail_dto_blocked_reasons_type_0 import ContractDetailDtoBlockedReasonsType0 # noqa: PLC0415
        from ..models.contract_detail_dto_custom_fields_type_0 import ContractDetailDtoCustomFieldsType0 # noqa: PLC0415
        from ..models.contract_detail_dto_sections_type_0 import ContractDetailDtoSectionsType0 # noqa: PLC0415
        from ..models.contract_item_dto import ContractItemDto # noqa: PLC0415
        from ..models.contract_related_dto import ContractRelatedDto # noqa: PLC0415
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

        opportunity_id: None | str | Unset
        if isinstance(self.opportunity_id, Unset):
            opportunity_id = UNSET
        elif isinstance(self.opportunity_id, UUID):
            opportunity_id = str(self.opportunity_id)
        else:
            opportunity_id = self.opportunity_id

        opportunity_name: None | str | Unset
        if isinstance(self.opportunity_name, Unset):
            opportunity_name = UNSET
        else:
            opportunity_name = self.opportunity_name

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

        assignee_id: str | Unset = UNSET
        if not isinstance(self.assignee_id, Unset):
            assignee_id = str(self.assignee_id)

        assignee_name: None | str | Unset
        if isinstance(self.assignee_name, Unset):
            assignee_name = UNSET
        else:
            assignee_name = self.assignee_name

        total_value = self.total_value

        discount_percent: float | None | Unset
        if isinstance(self.discount_percent, Unset):
            discount_percent = UNSET
        else:
            discount_percent = self.discount_percent

        discount_amount = self.discount_amount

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

        vat_amount = self.vat_amount

        total_with_vat = self.total_with_vat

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

        file_keys: list[str] | None | Unset
        if isinstance(self.file_keys, Unset):
            file_keys = UNSET
        elif isinstance(self.file_keys, list):
            file_keys = self.file_keys


        else:
            file_keys = self.file_keys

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

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        e_sign_status: None | str | Unset
        if isinstance(self.e_sign_status, Unset):
            e_sign_status = UNSET
        else:
            e_sign_status = self.e_sign_status

        e_sign_contract_id: None | str | Unset
        if isinstance(self.e_sign_contract_id, Unset):
            e_sign_contract_id = UNSET
        elif isinstance(self.e_sign_contract_id, UUID):
            e_sign_contract_id = str(self.e_sign_contract_id)
        else:
            e_sign_contract_id = self.e_sign_contract_id

        e_sign_sent_at: None | str | Unset
        if isinstance(self.e_sign_sent_at, Unset):
            e_sign_sent_at = UNSET
        elif isinstance(self.e_sign_sent_at, datetime.datetime):
            e_sign_sent_at = self.e_sign_sent_at.isoformat()
        else:
            e_sign_sent_at = self.e_sign_sent_at

        e_sign_signed_at: None | str | Unset
        if isinstance(self.e_sign_signed_at, Unset):
            e_sign_signed_at = UNSET
        elif isinstance(self.e_sign_signed_at, datetime.datetime):
            e_sign_signed_at = self.e_sign_signed_at.isoformat()
        else:
            e_sign_signed_at = self.e_sign_signed_at

        parent_contract_id: None | str | Unset
        if isinstance(self.parent_contract_id, Unset):
            parent_contract_id = UNSET
        elif isinstance(self.parent_contract_id, UUID):
            parent_contract_id = str(self.parent_contract_id)
        else:
            parent_contract_id = self.parent_contract_id

        parent_contract_code: None | str | Unset
        if isinstance(self.parent_contract_code, Unset):
            parent_contract_code = UNSET
        else:
            parent_contract_code = self.parent_contract_code

        relation_type: None | str | Unset
        if isinstance(self.relation_type, Unset):
            relation_type = UNSET
        else:
            relation_type = self.relation_type

        related_contracts: list[dict[str, Any]] | None | Unset
        if isinstance(self.related_contracts, Unset):
            related_contracts = UNSET
        elif isinstance(self.related_contracts, list):
            related_contracts = []
            for related_contracts_type_0_item_data in self.related_contracts:
                related_contracts_type_0_item = related_contracts_type_0_item_data.to_dict()
                related_contracts.append(related_contracts_type_0_item)


        else:
            related_contracts = self.related_contracts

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

        quotation_id: None | str | Unset
        if isinstance(self.quotation_id, Unset):
            quotation_id = UNSET
        elif isinstance(self.quotation_id, UUID):
            quotation_id = str(self.quotation_id)
        else:
            quotation_id = self.quotation_id

        quotation_code: None | str | Unset
        if isinstance(self.quotation_code, Unset):
            quotation_code = UNSET
        else:
            quotation_code = self.quotation_code

        content_html: None | str | Unset
        if isinstance(self.content_html, Unset):
            content_html = UNSET
        else:
            content_html = self.content_html

        custom_fields: dict[str, Any] | None | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        elif isinstance(self.custom_fields, ContractDetailDtoCustomFieldsType0):
            custom_fields = self.custom_fields.to_dict()
        else:
            custom_fields = self.custom_fields

        sections: dict[str, Any] | None | Unset
        if isinstance(self.sections, Unset):
            sections = UNSET
        elif isinstance(self.sections, ContractDetailDtoSectionsType0):
            sections = self.sections.to_dict()
        else:
            sections = self.sections

        e_sign_deadline: None | str | Unset
        if isinstance(self.e_sign_deadline, Unset):
            e_sign_deadline = UNSET
        elif isinstance(self.e_sign_deadline, datetime.datetime):
            e_sign_deadline = self.e_sign_deadline.isoformat()
        else:
            e_sign_deadline = self.e_sign_deadline

        print_template_id: None | str | Unset
        if isinstance(self.print_template_id, Unset):
            print_template_id = UNSET
        elif isinstance(self.print_template_id, UUID):
            print_template_id = str(self.print_template_id)
        else:
            print_template_id = self.print_template_id

        print_template_name: None | str | Unset
        if isinstance(self.print_template_name, Unset):
            print_template_name = UNSET
        else:
            print_template_name = self.print_template_name

        print_template_has_sign_anchors = self.print_template_has_sign_anchors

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
        elif isinstance(self.blocked_reasons, ContractDetailDtoBlockedReasonsType0):
            blocked_reasons = self.blocked_reasons.to_dict()
        else:
            blocked_reasons = self.blocked_reasons

        e_sign_order_mode: None | str | Unset
        if isinstance(self.e_sign_order_mode, Unset):
            e_sign_order_mode = UNSET
        else:
            e_sign_order_mode = self.e_sign_order_mode

        e_sign_method: None | str | Unset
        if isinstance(self.e_sign_method, Unset):
            e_sign_method = UNSET
        else:
            e_sign_method = self.e_sign_method

        auto_activate_attempted_at: None | str | Unset
        if isinstance(self.auto_activate_attempted_at, Unset):
            auto_activate_attempted_at = UNSET
        elif isinstance(self.auto_activate_attempted_at, datetime.datetime):
            auto_activate_attempted_at = self.auto_activate_attempted_at.isoformat()
        else:
            auto_activate_attempted_at = self.auto_activate_attempted_at

        auto_activate_error_code: None | str | Unset
        if isinstance(self.auto_activate_error_code, Unset):
            auto_activate_error_code = UNSET
        else:
            auto_activate_error_code = self.auto_activate_error_code

        auto_activate_error: None | str | Unset
        if isinstance(self.auto_activate_error, Unset):
            auto_activate_error = UNSET
        else:
            auto_activate_error = self.auto_activate_error

        auto_activate_snapshot: None | str | Unset
        if isinstance(self.auto_activate_snapshot, Unset):
            auto_activate_snapshot = UNSET
        else:
            auto_activate_snapshot = self.auto_activate_snapshot

        activated_at: None | str | Unset
        if isinstance(self.activated_at, Unset):
            activated_at = UNSET
        elif isinstance(self.activated_at, datetime.datetime):
            activated_at = self.activated_at.isoformat()
        else:
            activated_at = self.activated_at

        credited_user_id: None | str | Unset
        if isinstance(self.credited_user_id, Unset):
            credited_user_id = UNSET
        elif isinstance(self.credited_user_id, UUID):
            credited_user_id = str(self.credited_user_id)
        else:
            credited_user_id = self.credited_user_id

        credited_user_name: None | str | Unset
        if isinstance(self.credited_user_name, Unset):
            credited_user_name = UNSET
        else:
            credited_user_name = self.credited_user_name

        credit_splits: list[dict[str, Any]] | None | Unset
        if isinstance(self.credit_splits, Unset):
            credit_splits = UNSET
        elif isinstance(self.credit_splits, list):
            credit_splits = []
            for credit_splits_type_0_item_data in self.credit_splits:
                credit_splits_type_0_item = credit_splits_type_0_item_data.to_dict()
                credit_splits.append(credit_splits_type_0_item)


        else:
            credit_splits = self.credit_splits

        bundle_contract_id: None | str | Unset
        if isinstance(self.bundle_contract_id, Unset):
            bundle_contract_id = UNSET
        elif isinstance(self.bundle_contract_id, UUID):
            bundle_contract_id = str(self.bundle_contract_id)
        else:
            bundle_contract_id = self.bundle_contract_id

        bundle_contract_code: None | str | Unset
        if isinstance(self.bundle_contract_code, Unset):
            bundle_contract_code = UNSET
        else:
            bundle_contract_code = self.bundle_contract_code

        bundle_contract_name: None | str | Unset
        if isinstance(self.bundle_contract_name, Unset):
            bundle_contract_name = UNSET
        else:
            bundle_contract_name = self.bundle_contract_name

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
        if opportunity_id is not UNSET:
            field_dict["opportunityId"] = opportunity_id
        if opportunity_name is not UNSET:
            field_dict["opportunityName"] = opportunity_name
        if effective_date is not UNSET:
            field_dict["effectiveDate"] = effective_date
        if expiry_date is not UNSET:
            field_dict["expiryDate"] = expiry_date
        if assignee_id is not UNSET:
            field_dict["assigneeId"] = assignee_id
        if assignee_name is not UNSET:
            field_dict["assigneeName"] = assignee_name
        if total_value is not UNSET:
            field_dict["totalValue"] = total_value
        if discount_percent is not UNSET:
            field_dict["discountPercent"] = discount_percent
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if discount_description is not UNSET:
            field_dict["discountDescription"] = discount_description
        if vat_percent is not UNSET:
            field_dict["vatPercent"] = vat_percent
        if vat_included is not UNSET:
            field_dict["vatIncluded"] = vat_included
        if vat_amount is not UNSET:
            field_dict["vatAmount"] = vat_amount
        if total_with_vat is not UNSET:
            field_dict["totalWithVat"] = total_with_vat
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
        if file_keys is not UNSET:
            field_dict["fileKeys"] = file_keys
        if status is not UNSET:
            field_dict["status"] = status
        if items is not UNSET:
            field_dict["items"] = items
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if e_sign_status is not UNSET:
            field_dict["eSignStatus"] = e_sign_status
        if e_sign_contract_id is not UNSET:
            field_dict["eSignContractId"] = e_sign_contract_id
        if e_sign_sent_at is not UNSET:
            field_dict["eSignSentAt"] = e_sign_sent_at
        if e_sign_signed_at is not UNSET:
            field_dict["eSignSignedAt"] = e_sign_signed_at
        if parent_contract_id is not UNSET:
            field_dict["parentContractId"] = parent_contract_id
        if parent_contract_code is not UNSET:
            field_dict["parentContractCode"] = parent_contract_code
        if relation_type is not UNSET:
            field_dict["relationType"] = relation_type
        if related_contracts is not UNSET:
            field_dict["relatedContracts"] = related_contracts
        if partner_type is not UNSET:
            field_dict["partnerType"] = partner_type
        if contract_date is not UNSET:
            field_dict["contractDate"] = contract_date
        if delivery_terms is not UNSET:
            field_dict["deliveryTerms"] = delivery_terms
        if gift_terms is not UNSET:
            field_dict["giftTerms"] = gift_terms
        if quotation_id is not UNSET:
            field_dict["quotationId"] = quotation_id
        if quotation_code is not UNSET:
            field_dict["quotationCode"] = quotation_code
        if content_html is not UNSET:
            field_dict["contentHtml"] = content_html
        if custom_fields is not UNSET:
            field_dict["customFields"] = custom_fields
        if sections is not UNSET:
            field_dict["sections"] = sections
        if e_sign_deadline is not UNSET:
            field_dict["eSignDeadline"] = e_sign_deadline
        if print_template_id is not UNSET:
            field_dict["printTemplateId"] = print_template_id
        if print_template_name is not UNSET:
            field_dict["printTemplateName"] = print_template_name
        if print_template_has_sign_anchors is not UNSET:
            field_dict["printTemplateHasSignAnchors"] = print_template_has_sign_anchors
        if allowed_actions is not UNSET:
            field_dict["allowedActions"] = allowed_actions
        if blocked_reasons is not UNSET:
            field_dict["blockedReasons"] = blocked_reasons
        if e_sign_order_mode is not UNSET:
            field_dict["eSignOrderMode"] = e_sign_order_mode
        if e_sign_method is not UNSET:
            field_dict["eSignMethod"] = e_sign_method
        if auto_activate_attempted_at is not UNSET:
            field_dict["autoActivateAttemptedAt"] = auto_activate_attempted_at
        if auto_activate_error_code is not UNSET:
            field_dict["autoActivateErrorCode"] = auto_activate_error_code
        if auto_activate_error is not UNSET:
            field_dict["autoActivateError"] = auto_activate_error
        if auto_activate_snapshot is not UNSET:
            field_dict["autoActivateSnapshot"] = auto_activate_snapshot
        if activated_at is not UNSET:
            field_dict["activatedAt"] = activated_at
        if credited_user_id is not UNSET:
            field_dict["creditedUserId"] = credited_user_id
        if credited_user_name is not UNSET:
            field_dict["creditedUserName"] = credited_user_name
        if credit_splits is not UNSET:
            field_dict["creditSplits"] = credit_splits
        if bundle_contract_id is not UNSET:
            field_dict["bundleContractId"] = bundle_contract_id
        if bundle_contract_code is not UNSET:
            field_dict["bundleContractCode"] = bundle_contract_code
        if bundle_contract_name is not UNSET:
            field_dict["bundleContractName"] = bundle_contract_name
        if follows_contact_assignee_id is not UNSET:
            field_dict["followsContactAssigneeId"] = follows_contact_assignee_id
        if follows_contact_assignee_name is not UNSET:
            field_dict["followsContactAssigneeName"] = follows_contact_assignee_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_credit_share_dto import ContractCreditShareDto # noqa: PLC0415
        from ..models.contract_detail_dto_blocked_reasons_type_0 import ContractDetailDtoBlockedReasonsType0 # noqa: PLC0415
        from ..models.contract_detail_dto_custom_fields_type_0 import ContractDetailDtoCustomFieldsType0 # noqa: PLC0415
        from ..models.contract_detail_dto_sections_type_0 import ContractDetailDtoSectionsType0 # noqa: PLC0415
        from ..models.contract_item_dto import ContractItemDto # noqa: PLC0415
        from ..models.contract_related_dto import ContractRelatedDto # noqa: PLC0415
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


        def _parse_opportunity_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        opportunity_name = _parse_opportunity_name(d.pop("opportunityName", UNSET))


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


        total_value = d.pop("totalValue", UNSET)

        def _parse_discount_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount_percent = _parse_discount_percent(d.pop("discountPercent", UNSET))


        discount_amount = d.pop("discountAmount", UNSET)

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

        vat_amount = d.pop("vatAmount", UNSET)

        total_with_vat = d.pop("totalWithVat", UNSET)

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


        def _parse_file_keys(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                file_keys_type_0 = cast(list[str], data)

                return file_keys_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        file_keys = _parse_file_keys(d.pop("fileKeys", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_items(data: object) -> list[ContractItemDto] | None | Unset:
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
                    items_type_0_item = ContractItemDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContractItemDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_e_sign_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        e_sign_status = _parse_e_sign_status(d.pop("eSignStatus", UNSET))


        def _parse_e_sign_contract_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                e_sign_contract_id_type_0 = UUID(data)



                return e_sign_contract_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        e_sign_contract_id = _parse_e_sign_contract_id(d.pop("eSignContractId", UNSET))


        def _parse_e_sign_sent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                e_sign_sent_at_type_0 = datetime.datetime.fromisoformat(data)



                return e_sign_sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        e_sign_sent_at = _parse_e_sign_sent_at(d.pop("eSignSentAt", UNSET))


        def _parse_e_sign_signed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                e_sign_signed_at_type_0 = datetime.datetime.fromisoformat(data)



                return e_sign_signed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        e_sign_signed_at = _parse_e_sign_signed_at(d.pop("eSignSignedAt", UNSET))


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


        def _parse_parent_contract_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        parent_contract_code = _parse_parent_contract_code(d.pop("parentContractCode", UNSET))


        def _parse_relation_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        relation_type = _parse_relation_type(d.pop("relationType", UNSET))


        def _parse_related_contracts(data: object) -> list[ContractRelatedDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                related_contracts_type_0 = []
                _related_contracts_type_0 = data
                for related_contracts_type_0_item_data in (_related_contracts_type_0):
                    related_contracts_type_0_item = ContractRelatedDto.from_dict(related_contracts_type_0_item_data)



                    related_contracts_type_0.append(related_contracts_type_0_item)

                return related_contracts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContractRelatedDto] | None | Unset, data)

        related_contracts = _parse_related_contracts(d.pop("relatedContracts", UNSET))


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


        def _parse_quotation_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                quotation_id_type_0 = UUID(data)



                return quotation_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        quotation_id = _parse_quotation_id(d.pop("quotationId", UNSET))


        def _parse_quotation_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quotation_code = _parse_quotation_code(d.pop("quotationCode", UNSET))


        def _parse_content_html(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content_html = _parse_content_html(d.pop("contentHtml", UNSET))


        def _parse_custom_fields(data: object) -> ContractDetailDtoCustomFieldsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_fields_type_0 = ContractDetailDtoCustomFieldsType0.from_dict(data)



                return custom_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ContractDetailDtoCustomFieldsType0 | None | Unset, data)

        custom_fields = _parse_custom_fields(d.pop("customFields", UNSET))


        def _parse_sections(data: object) -> ContractDetailDtoSectionsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sections_type_0 = ContractDetailDtoSectionsType0.from_dict(data)



                return sections_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ContractDetailDtoSectionsType0 | None | Unset, data)

        sections = _parse_sections(d.pop("sections", UNSET))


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


        def _parse_print_template_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        print_template_name = _parse_print_template_name(d.pop("printTemplateName", UNSET))


        print_template_has_sign_anchors = d.pop("printTemplateHasSignAnchors", UNSET)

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


        def _parse_blocked_reasons(data: object) -> ContractDetailDtoBlockedReasonsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                blocked_reasons_type_0 = ContractDetailDtoBlockedReasonsType0.from_dict(data)



                return blocked_reasons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ContractDetailDtoBlockedReasonsType0 | None | Unset, data)

        blocked_reasons = _parse_blocked_reasons(d.pop("blockedReasons", UNSET))


        def _parse_e_sign_order_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        e_sign_order_mode = _parse_e_sign_order_mode(d.pop("eSignOrderMode", UNSET))


        def _parse_e_sign_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        e_sign_method = _parse_e_sign_method(d.pop("eSignMethod", UNSET))


        def _parse_auto_activate_attempted_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                auto_activate_attempted_at_type_0 = datetime.datetime.fromisoformat(data)



                return auto_activate_attempted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        auto_activate_attempted_at = _parse_auto_activate_attempted_at(d.pop("autoActivateAttemptedAt", UNSET))


        def _parse_auto_activate_error_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        auto_activate_error_code = _parse_auto_activate_error_code(d.pop("autoActivateErrorCode", UNSET))


        def _parse_auto_activate_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        auto_activate_error = _parse_auto_activate_error(d.pop("autoActivateError", UNSET))


        def _parse_auto_activate_snapshot(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        auto_activate_snapshot = _parse_auto_activate_snapshot(d.pop("autoActivateSnapshot", UNSET))


        def _parse_activated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                activated_at_type_0 = datetime.datetime.fromisoformat(data)



                return activated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        activated_at = _parse_activated_at(d.pop("activatedAt", UNSET))


        def _parse_credited_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                credited_user_id_type_0 = UUID(data)



                return credited_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        credited_user_id = _parse_credited_user_id(d.pop("creditedUserId", UNSET))


        def _parse_credited_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        credited_user_name = _parse_credited_user_name(d.pop("creditedUserName", UNSET))


        def _parse_credit_splits(data: object) -> list[ContractCreditShareDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                credit_splits_type_0 = []
                _credit_splits_type_0 = data
                for credit_splits_type_0_item_data in (_credit_splits_type_0):
                    credit_splits_type_0_item = ContractCreditShareDto.from_dict(credit_splits_type_0_item_data)



                    credit_splits_type_0.append(credit_splits_type_0_item)

                return credit_splits_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContractCreditShareDto] | None | Unset, data)

        credit_splits = _parse_credit_splits(d.pop("creditSplits", UNSET))


        def _parse_bundle_contract_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bundle_contract_id_type_0 = UUID(data)



                return bundle_contract_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        bundle_contract_id = _parse_bundle_contract_id(d.pop("bundleContractId", UNSET))


        def _parse_bundle_contract_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bundle_contract_code = _parse_bundle_contract_code(d.pop("bundleContractCode", UNSET))


        def _parse_bundle_contract_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bundle_contract_name = _parse_bundle_contract_name(d.pop("bundleContractName", UNSET))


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


        contract_detail_dto = cls(
            id=id,
            code=code,
            name=name,
            contact_id=contact_id,
            contact_name=contact_name,
            opportunity_id=opportunity_id,
            opportunity_name=opportunity_name,
            effective_date=effective_date,
            expiry_date=expiry_date,
            assignee_id=assignee_id,
            assignee_name=assignee_name,
            total_value=total_value,
            discount_percent=discount_percent,
            discount_amount=discount_amount,
            discount_description=discount_description,
            vat_percent=vat_percent,
            vat_included=vat_included,
            vat_amount=vat_amount,
            total_with_vat=total_with_vat,
            payment_method=payment_method,
            notes=notes,
            party_a_info=party_a_info,
            party_b_info=party_b_info,
            contract_terms=contract_terms,
            payment_terms=payment_terms,
            warranty_terms=warranty_terms,
            payment_schedule=payment_schedule,
            file_keys=file_keys,
            status=status,
            items=items,
            created_at=created_at,
            e_sign_status=e_sign_status,
            e_sign_contract_id=e_sign_contract_id,
            e_sign_sent_at=e_sign_sent_at,
            e_sign_signed_at=e_sign_signed_at,
            parent_contract_id=parent_contract_id,
            parent_contract_code=parent_contract_code,
            relation_type=relation_type,
            related_contracts=related_contracts,
            partner_type=partner_type,
            contract_date=contract_date,
            delivery_terms=delivery_terms,
            gift_terms=gift_terms,
            quotation_id=quotation_id,
            quotation_code=quotation_code,
            content_html=content_html,
            custom_fields=custom_fields,
            sections=sections,
            e_sign_deadline=e_sign_deadline,
            print_template_id=print_template_id,
            print_template_name=print_template_name,
            print_template_has_sign_anchors=print_template_has_sign_anchors,
            allowed_actions=allowed_actions,
            blocked_reasons=blocked_reasons,
            e_sign_order_mode=e_sign_order_mode,
            e_sign_method=e_sign_method,
            auto_activate_attempted_at=auto_activate_attempted_at,
            auto_activate_error_code=auto_activate_error_code,
            auto_activate_error=auto_activate_error,
            auto_activate_snapshot=auto_activate_snapshot,
            activated_at=activated_at,
            credited_user_id=credited_user_id,
            credited_user_name=credited_user_name,
            credit_splits=credit_splits,
            bundle_contract_id=bundle_contract_id,
            bundle_contract_code=bundle_contract_code,
            bundle_contract_name=bundle_contract_name,
            follows_contact_assignee_id=follows_contact_assignee_id,
            follows_contact_assignee_name=follows_contact_assignee_name,
        )

        return contract_detail_dto

