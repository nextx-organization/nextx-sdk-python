from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.quality_issue_summary_dto_severity import check_quality_issue_summary_dto_severity
from ..models.quality_issue_summary_dto_severity import QualityIssueSummaryDtoSeverity
from ..models.quality_issue_summary_dto_source import check_quality_issue_summary_dto_source
from ..models.quality_issue_summary_dto_source import QualityIssueSummaryDtoSource
from ..models.quality_issue_summary_dto_step import check_quality_issue_summary_dto_step
from ..models.quality_issue_summary_dto_step import QualityIssueSummaryDtoStep
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="QualityIssueSummaryDto")



@_attrs_define
class QualityIssueSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    title: None | str | Unset = UNSET
    """ Tiêu đề """
    severity: QualityIssueSummaryDtoSeverity | Unset = UNSET
    """ Mức độ: `MINOR` nhẹ, `MAJOR` nặng, `CRITICAL` nghiêm trọng """
    source: QualityIssueSummaryDtoSource | Unset = UNSET
    """ Nguồn """
    source_ref: None | str | Unset = UNSET
    """ Mã tham chiếu của nguồn """
    step: QualityIssueSummaryDtoStep | Unset = UNSET
    """ Bước xử lý: `RECORDED` đã ghi nhận, `CONTAINMENT` khoanh vùng, `ROOT_CAUSE` tìm nguyên nhân, `CORRECTION`
    khắc phục, `EFFECTIVENESS` kiểm hiệu quả, `CLOSED` đã đóng, `CANCELLED` đã huỷ """
    occurred_on: datetime.date | Unset = UNSET
    """ Ngày xảy ra """
    owner_id: None | Unset | UUID = UNSET
    """ Id người phụ trách """
    product_id: None | Unset | UUID = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    lot_no: None | str | Unset = UNSET
    """ Số lô """
    supplier_id: None | Unset | UUID = UNSET
    """ Id nhà cung cấp """
    customer_name: None | str | Unset = UNSET
    """ Tên khách hàng """
    open_actions: int | Unset = UNSET
    """ Số hành động chưa xong """
    overdue_actions: int | Unset = UNSET
    """ Số hành động quá hạn """
    effectiveness_due_on: datetime.date | None | Unset = UNSET
    """ Hạn kiểm tra hiệu quả """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    closed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm đóng """





    def to_dict(self) -> dict[str, Any]:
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

        severity: str | Unset = UNSET
        if not isinstance(self.severity, Unset):
            severity = self.severity


        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source


        source_ref: None | str | Unset
        if isinstance(self.source_ref, Unset):
            source_ref = UNSET
        else:
            source_ref = self.source_ref

        step: str | Unset = UNSET
        if not isinstance(self.step, Unset):
            step = self.step


        occurred_on: str | Unset = UNSET
        if not isinstance(self.occurred_on, Unset):
            occurred_on = self.occurred_on.isoformat()

        owner_id: None | str | Unset
        if isinstance(self.owner_id, Unset):
            owner_id = UNSET
        elif isinstance(self.owner_id, UUID):
            owner_id = str(self.owner_id)
        else:
            owner_id = self.owner_id

        product_id: None | str | Unset
        if isinstance(self.product_id, Unset):
            product_id = UNSET
        elif isinstance(self.product_id, UUID):
            product_id = str(self.product_id)
        else:
            product_id = self.product_id

        variant_id: None | str | Unset
        if isinstance(self.variant_id, Unset):
            variant_id = UNSET
        elif isinstance(self.variant_id, UUID):
            variant_id = str(self.variant_id)
        else:
            variant_id = self.variant_id

        lot_no: None | str | Unset
        if isinstance(self.lot_no, Unset):
            lot_no = UNSET
        else:
            lot_no = self.lot_no

        supplier_id: None | str | Unset
        if isinstance(self.supplier_id, Unset):
            supplier_id = UNSET
        elif isinstance(self.supplier_id, UUID):
            supplier_id = str(self.supplier_id)
        else:
            supplier_id = self.supplier_id

        customer_name: None | str | Unset
        if isinstance(self.customer_name, Unset):
            customer_name = UNSET
        else:
            customer_name = self.customer_name

        open_actions = self.open_actions

        overdue_actions = self.overdue_actions

        effectiveness_due_on: None | str | Unset
        if isinstance(self.effectiveness_due_on, Unset):
            effectiveness_due_on = UNSET
        elif isinstance(self.effectiveness_due_on, datetime.date):
            effectiveness_due_on = self.effectiveness_due_on.isoformat()
        else:
            effectiveness_due_on = self.effectiveness_due_on

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        closed_at: None | str | Unset
        if isinstance(self.closed_at, Unset):
            closed_at = UNSET
        elif isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if title is not UNSET:
            field_dict["title"] = title
        if severity is not UNSET:
            field_dict["severity"] = severity
        if source is not UNSET:
            field_dict["source"] = source
        if source_ref is not UNSET:
            field_dict["sourceRef"] = source_ref
        if step is not UNSET:
            field_dict["step"] = step
        if occurred_on is not UNSET:
            field_dict["occurredOn"] = occurred_on
        if owner_id is not UNSET:
            field_dict["ownerId"] = owner_id
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if lot_no is not UNSET:
            field_dict["lotNo"] = lot_no
        if supplier_id is not UNSET:
            field_dict["supplierId"] = supplier_id
        if customer_name is not UNSET:
            field_dict["customerName"] = customer_name
        if open_actions is not UNSET:
            field_dict["openActions"] = open_actions
        if overdue_actions is not UNSET:
            field_dict["overdueActions"] = overdue_actions
        if effectiveness_due_on is not UNSET:
            field_dict["effectivenessDueOn"] = effectiveness_due_on
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if closed_at is not UNSET:
            field_dict["closedAt"] = closed_at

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


        _severity = d.pop("severity", UNSET)
        severity: QualityIssueSummaryDtoSeverity | Unset
        if isinstance(_severity,  Unset):
            severity = UNSET
        else:
            severity = check_quality_issue_summary_dto_severity(_severity)




        _source = d.pop("source", UNSET)
        source: QualityIssueSummaryDtoSource | Unset
        if isinstance(_source,  Unset):
            source = UNSET
        else:
            source = check_quality_issue_summary_dto_source(_source)




        def _parse_source_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_ref = _parse_source_ref(d.pop("sourceRef", UNSET))


        _step = d.pop("step", UNSET)
        step: QualityIssueSummaryDtoStep | Unset
        if isinstance(_step,  Unset):
            step = UNSET
        else:
            step = check_quality_issue_summary_dto_step(_step)




        _occurred_on = d.pop("occurredOn", UNSET)
        occurred_on: datetime.date | Unset
        if isinstance(_occurred_on,  Unset):
            occurred_on = UNSET
        else:
            occurred_on = datetime.date.fromisoformat(_occurred_on)




        def _parse_owner_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                owner_id_type_0 = UUID(data)



                return owner_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        owner_id = _parse_owner_id(d.pop("ownerId", UNSET))


        def _parse_product_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                product_id_type_0 = UUID(data)



                return product_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        product_id = _parse_product_id(d.pop("productId", UNSET))


        def _parse_variant_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                variant_id_type_0 = UUID(data)



                return variant_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        variant_id = _parse_variant_id(d.pop("variantId", UNSET))


        def _parse_lot_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lot_no = _parse_lot_no(d.pop("lotNo", UNSET))


        def _parse_supplier_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                supplier_id_type_0 = UUID(data)



                return supplier_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        supplier_id = _parse_supplier_id(d.pop("supplierId", UNSET))


        def _parse_customer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_name = _parse_customer_name(d.pop("customerName", UNSET))


        open_actions = d.pop("openActions", UNSET)

        overdue_actions = d.pop("overdueActions", UNSET)

        def _parse_effectiveness_due_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                effectiveness_due_on_type_0 = datetime.date.fromisoformat(data)



                return effectiveness_due_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        effectiveness_due_on = _parse_effectiveness_due_on(d.pop("effectivenessDueOn", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_closed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = datetime.datetime.fromisoformat(data)



                return closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        closed_at = _parse_closed_at(d.pop("closedAt", UNSET))


        quality_issue_summary_dto = cls(
            id=id,
            code=code,
            title=title,
            severity=severity,
            source=source,
            source_ref=source_ref,
            step=step,
            occurred_on=occurred_on,
            owner_id=owner_id,
            product_id=product_id,
            variant_id=variant_id,
            lot_no=lot_no,
            supplier_id=supplier_id,
            customer_name=customer_name,
            open_actions=open_actions,
            overdue_actions=overdue_actions,
            effectiveness_due_on=effectiveness_due_on,
            created_at=created_at,
            closed_at=closed_at,
        )

        return quality_issue_summary_dto

