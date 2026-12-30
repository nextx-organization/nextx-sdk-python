from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.project_item_dto_design_status import check_project_item_dto_design_status
from ..models.project_item_dto_design_status import ProjectItemDtoDesignStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.project_bom_dto import ProjectBomDto
  from ..models.project_order_dto import ProjectOrderDto





T = TypeVar("T", bound="ProjectItemDto")



@_attrs_define
class ProjectItemDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    item_no: int | Unset = UNSET
    """ Số thứ tự hạng mục """
    name: None | str | Unset = UNSET
    """ Tên """
    product_id: None | Unset | UUID = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    qty: float | Unset = UNSET
    """ Số lượng """
    uom: None | str | Unset = UNSET
    """ Đơn vị tính """
    bom: ProjectBomDto | Unset = UNSET
    bom_id: None | Unset | UUID = UNSET
    """ Id định mức """
    design_status: ProjectItemDtoDesignStatus | Unset = UNSET
    """ Tình trạng bản vẽ: `NONE` chưa có, `DRAWING` đang vẽ, `REVISING` đang sửa, `APPROVED` đã duyệt """
    design_revision: int | Unset = UNSET
    """ Số lần sửa bản vẽ """
    design_note: None | str | Unset = UNSET
    """ Ghi chú bản vẽ """
    design_approved_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm duyệt bản vẽ """
    designer_id: None | Unset | UUID = UNSET
    """ Id người thiết kế """
    design_due_on: datetime.date | None | Unset = UNSET
    """ Hạn xong bản vẽ """
    due_on: datetime.date | None | Unset = UNSET
    """ Hạn hoàn thành """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    progress_pct: float | Unset = UNSET
    """ Tiến độ, % """
    manual_progress_pct: float | None | Unset = UNSET
    """ Tiến độ nhập tay, % """
    estimated_amount: float | None | Unset = UNSET
    """ Chi phí dự kiến, VND; `null` khi khoá thiếu quyền `mrp.cost.view` """
    actual_amount: float | None | Unset = UNSET
    """ Chi phí thực tế, VND; `null` khi khoá thiếu quyền `mrp.cost.view` """
    committed_amount: float | None | Unset = UNSET
    """ Tiền hàng đã đặt mua riêng, VND; `null` khi khoá thiếu quyền `mrp.cost.view` """
    unordered_qty: float | Unset = UNSET
    """ Số lượng chưa có lệnh sản xuất """
    orders: list[ProjectOrderDto] | None | Unset = UNSET
    """ Các lệnh sản xuất của hạng mục """





    def to_dict(self) -> dict[str, Any]:
        from ..models.project_bom_dto import ProjectBomDto # noqa: PLC0415
        from ..models.project_order_dto import ProjectOrderDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        item_no = self.item_no

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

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

        qty = self.qty

        uom: None | str | Unset
        if isinstance(self.uom, Unset):
            uom = UNSET
        else:
            uom = self.uom

        bom: dict[str, Any] | Unset = UNSET
        if not isinstance(self.bom, Unset):
            bom = self.bom.to_dict()

        bom_id: None | str | Unset
        if isinstance(self.bom_id, Unset):
            bom_id = UNSET
        elif isinstance(self.bom_id, UUID):
            bom_id = str(self.bom_id)
        else:
            bom_id = self.bom_id

        design_status: str | Unset = UNSET
        if not isinstance(self.design_status, Unset):
            design_status = self.design_status


        design_revision = self.design_revision

        design_note: None | str | Unset
        if isinstance(self.design_note, Unset):
            design_note = UNSET
        else:
            design_note = self.design_note

        design_approved_at: None | str | Unset
        if isinstance(self.design_approved_at, Unset):
            design_approved_at = UNSET
        elif isinstance(self.design_approved_at, datetime.datetime):
            design_approved_at = self.design_approved_at.isoformat()
        else:
            design_approved_at = self.design_approved_at

        designer_id: None | str | Unset
        if isinstance(self.designer_id, Unset):
            designer_id = UNSET
        elif isinstance(self.designer_id, UUID):
            designer_id = str(self.designer_id)
        else:
            designer_id = self.designer_id

        design_due_on: None | str | Unset
        if isinstance(self.design_due_on, Unset):
            design_due_on = UNSET
        elif isinstance(self.design_due_on, datetime.date):
            design_due_on = self.design_due_on.isoformat()
        else:
            design_due_on = self.design_due_on

        due_on: None | str | Unset
        if isinstance(self.due_on, Unset):
            due_on = UNSET
        elif isinstance(self.due_on, datetime.date):
            due_on = self.due_on.isoformat()
        else:
            due_on = self.due_on

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        progress_pct = self.progress_pct

        manual_progress_pct: float | None | Unset
        if isinstance(self.manual_progress_pct, Unset):
            manual_progress_pct = UNSET
        else:
            manual_progress_pct = self.manual_progress_pct

        estimated_amount: float | None | Unset
        if isinstance(self.estimated_amount, Unset):
            estimated_amount = UNSET
        else:
            estimated_amount = self.estimated_amount

        actual_amount: float | None | Unset
        if isinstance(self.actual_amount, Unset):
            actual_amount = UNSET
        else:
            actual_amount = self.actual_amount

        committed_amount: float | None | Unset
        if isinstance(self.committed_amount, Unset):
            committed_amount = UNSET
        else:
            committed_amount = self.committed_amount

        unordered_qty = self.unordered_qty

        orders: list[dict[str, Any]] | None | Unset
        if isinstance(self.orders, Unset):
            orders = UNSET
        elif isinstance(self.orders, list):
            orders = []
            for orders_type_0_item_data in self.orders:
                orders_type_0_item = orders_type_0_item_data.to_dict()
                orders.append(orders_type_0_item)


        else:
            orders = self.orders


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if item_no is not UNSET:
            field_dict["itemNo"] = item_no
        if name is not UNSET:
            field_dict["name"] = name
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if qty is not UNSET:
            field_dict["qty"] = qty
        if uom is not UNSET:
            field_dict["uom"] = uom
        if bom is not UNSET:
            field_dict["bom"] = bom
        if bom_id is not UNSET:
            field_dict["bomId"] = bom_id
        if design_status is not UNSET:
            field_dict["designStatus"] = design_status
        if design_revision is not UNSET:
            field_dict["designRevision"] = design_revision
        if design_note is not UNSET:
            field_dict["designNote"] = design_note
        if design_approved_at is not UNSET:
            field_dict["designApprovedAt"] = design_approved_at
        if designer_id is not UNSET:
            field_dict["designerId"] = designer_id
        if design_due_on is not UNSET:
            field_dict["designDueOn"] = design_due_on
        if due_on is not UNSET:
            field_dict["dueOn"] = due_on
        if note is not UNSET:
            field_dict["note"] = note
        if progress_pct is not UNSET:
            field_dict["progressPct"] = progress_pct
        if manual_progress_pct is not UNSET:
            field_dict["manualProgressPct"] = manual_progress_pct
        if estimated_amount is not UNSET:
            field_dict["estimatedAmount"] = estimated_amount
        if actual_amount is not UNSET:
            field_dict["actualAmount"] = actual_amount
        if committed_amount is not UNSET:
            field_dict["committedAmount"] = committed_amount
        if unordered_qty is not UNSET:
            field_dict["unorderedQty"] = unordered_qty
        if orders is not UNSET:
            field_dict["orders"] = orders

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.project_bom_dto import ProjectBomDto # noqa: PLC0415
        from ..models.project_order_dto import ProjectOrderDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        item_no = d.pop("itemNo", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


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


        qty = d.pop("qty", UNSET)

        def _parse_uom(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        uom = _parse_uom(d.pop("uom", UNSET))


        _bom = d.pop("bom", UNSET)
        bom: ProjectBomDto | Unset
        if isinstance(_bom,  Unset):
            bom = UNSET
        else:
            bom = ProjectBomDto.from_dict(_bom)




        def _parse_bom_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bom_id_type_0 = UUID(data)



                return bom_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        bom_id = _parse_bom_id(d.pop("bomId", UNSET))


        _design_status = d.pop("designStatus", UNSET)
        design_status: ProjectItemDtoDesignStatus | Unset
        if isinstance(_design_status,  Unset):
            design_status = UNSET
        else:
            design_status = check_project_item_dto_design_status(_design_status)




        design_revision = d.pop("designRevision", UNSET)

        def _parse_design_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        design_note = _parse_design_note(d.pop("designNote", UNSET))


        def _parse_design_approved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                design_approved_at_type_0 = datetime.datetime.fromisoformat(data)



                return design_approved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        design_approved_at = _parse_design_approved_at(d.pop("designApprovedAt", UNSET))


        def _parse_designer_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                designer_id_type_0 = UUID(data)



                return designer_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        designer_id = _parse_designer_id(d.pop("designerId", UNSET))


        def _parse_design_due_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                design_due_on_type_0 = datetime.date.fromisoformat(data)



                return design_due_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        design_due_on = _parse_design_due_on(d.pop("designDueOn", UNSET))


        def _parse_due_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_on_type_0 = datetime.date.fromisoformat(data)



                return due_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        due_on = _parse_due_on(d.pop("dueOn", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        progress_pct = d.pop("progressPct", UNSET)

        def _parse_manual_progress_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        manual_progress_pct = _parse_manual_progress_pct(d.pop("manualProgressPct", UNSET))


        def _parse_estimated_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        estimated_amount = _parse_estimated_amount(d.pop("estimatedAmount", UNSET))


        def _parse_actual_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        actual_amount = _parse_actual_amount(d.pop("actualAmount", UNSET))


        def _parse_committed_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        committed_amount = _parse_committed_amount(d.pop("committedAmount", UNSET))


        unordered_qty = d.pop("unorderedQty", UNSET)

        def _parse_orders(data: object) -> list[ProjectOrderDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                orders_type_0 = []
                _orders_type_0 = data
                for orders_type_0_item_data in (_orders_type_0):
                    orders_type_0_item = ProjectOrderDto.from_dict(orders_type_0_item_data)



                    orders_type_0.append(orders_type_0_item)

                return orders_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProjectOrderDto] | None | Unset, data)

        orders = _parse_orders(d.pop("orders", UNSET))


        project_item_dto = cls(
            id=id,
            item_no=item_no,
            name=name,
            product_id=product_id,
            variant_id=variant_id,
            qty=qty,
            uom=uom,
            bom=bom,
            bom_id=bom_id,
            design_status=design_status,
            design_revision=design_revision,
            design_note=design_note,
            design_approved_at=design_approved_at,
            designer_id=designer_id,
            design_due_on=design_due_on,
            due_on=due_on,
            note=note,
            progress_pct=progress_pct,
            manual_progress_pct=manual_progress_pct,
            estimated_amount=estimated_amount,
            actual_amount=actual_amount,
            committed_amount=committed_amount,
            unordered_qty=unordered_qty,
            orders=orders,
        )

        return project_item_dto

