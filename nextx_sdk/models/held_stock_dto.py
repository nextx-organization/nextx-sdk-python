from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.held_stock_dto_result import check_held_stock_dto_result
from ..models.held_stock_dto_result import HeldStockDtoResult
from ..models.held_stock_dto_state import check_held_stock_dto_state
from ..models.held_stock_dto_state import HeldStockDtoState
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="HeldStockDto")



@_attrs_define
class HeldStockDto:
    

    hold_id: None | Unset | UUID = UNSET
    """ Id lần khoá hàng, `null` khi thành phẩm chưa nhập kho """
    state: HeldStockDtoState | Unset = UNSET
    """ Tình trạng: `PENDING` chờ kiểm, `BLOCKED` bị khoá, `IN_WORKSHOP` còn ở xưởng """
    code: None | str | Unset = UNSET
    """ Mã """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    lot_id: None | Unset | UUID = UNSET
    """ Id lô hàng """
    lot_no: None | str | Unset = UNSET
    """ Số lô """
    qty: float | Unset = UNSET
    """ Số lượng """
    stock_qty: float | Unset = UNSET
    """ Số lượng kho thật sự giữ được """
    decidable_qty: float | Unset = UNSET
    """ Số lượng còn có thể quyết định """
    sync_pending: bool | Unset = UNSET
    """ `true` khi đang chờ cập nhật sang kho """
    sync_error: None | str | Unset = UNSET
    """ Lỗi đồng bộ """
    inspection_id: None | Unset | UUID = UNSET
    """ Id phiếu kiểm """
    plan_name: None | str | Unset = UNSET
    """ Tên kế hoạch kiểm """
    result: HeldStockDtoResult | Unset = UNSET
    """ Kết quả """
    total_criteria: int | Unset = UNSET
    """ Số tiêu chí """
    done_criteria: int | Unset = UNSET
    """ Số tiêu chí đã đủ số liệu """
    result_due_at: datetime.datetime | None | Unset = UNSET
    """ Hẹn có kết quả phòng thí nghiệm """
    supplier_id: None | Unset | UUID = UNSET
    """ Id nhà cung cấp """
    document_no: None | str | Unset = UNSET
    """ Số chứng từ """
    order_id: None | Unset | UUID = UNSET
    """ Id lệnh sản xuất """
    order_code: None | str | Unset = UNSET
    """ Mã lệnh sản xuất """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    issue_id: None | Unset | UUID = UNSET
    """ Id sự cố chất lượng """
    configuration_label: None | str | Unset = UNSET
    """ Tên cấu hình sản phẩm """





    def to_dict(self) -> dict[str, Any]:
        hold_id: None | str | Unset
        if isinstance(self.hold_id, Unset):
            hold_id = UNSET
        elif isinstance(self.hold_id, UUID):
            hold_id = str(self.hold_id)
        else:
            hold_id = self.hold_id

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state


        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        product_id: str | Unset = UNSET
        if not isinstance(self.product_id, Unset):
            product_id = str(self.product_id)

        variant_id: None | str | Unset
        if isinstance(self.variant_id, Unset):
            variant_id = UNSET
        elif isinstance(self.variant_id, UUID):
            variant_id = str(self.variant_id)
        else:
            variant_id = self.variant_id

        lot_id: None | str | Unset
        if isinstance(self.lot_id, Unset):
            lot_id = UNSET
        elif isinstance(self.lot_id, UUID):
            lot_id = str(self.lot_id)
        else:
            lot_id = self.lot_id

        lot_no: None | str | Unset
        if isinstance(self.lot_no, Unset):
            lot_no = UNSET
        else:
            lot_no = self.lot_no

        qty = self.qty

        stock_qty = self.stock_qty

        decidable_qty = self.decidable_qty

        sync_pending = self.sync_pending

        sync_error: None | str | Unset
        if isinstance(self.sync_error, Unset):
            sync_error = UNSET
        else:
            sync_error = self.sync_error

        inspection_id: None | str | Unset
        if isinstance(self.inspection_id, Unset):
            inspection_id = UNSET
        elif isinstance(self.inspection_id, UUID):
            inspection_id = str(self.inspection_id)
        else:
            inspection_id = self.inspection_id

        plan_name: None | str | Unset
        if isinstance(self.plan_name, Unset):
            plan_name = UNSET
        else:
            plan_name = self.plan_name

        result: str | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result


        total_criteria = self.total_criteria

        done_criteria = self.done_criteria

        result_due_at: None | str | Unset
        if isinstance(self.result_due_at, Unset):
            result_due_at = UNSET
        elif isinstance(self.result_due_at, datetime.datetime):
            result_due_at = self.result_due_at.isoformat()
        else:
            result_due_at = self.result_due_at

        supplier_id: None | str | Unset
        if isinstance(self.supplier_id, Unset):
            supplier_id = UNSET
        elif isinstance(self.supplier_id, UUID):
            supplier_id = str(self.supplier_id)
        else:
            supplier_id = self.supplier_id

        document_no: None | str | Unset
        if isinstance(self.document_no, Unset):
            document_no = UNSET
        else:
            document_no = self.document_no

        order_id: None | str | Unset
        if isinstance(self.order_id, Unset):
            order_id = UNSET
        elif isinstance(self.order_id, UUID):
            order_id = str(self.order_id)
        else:
            order_id = self.order_id

        order_code: None | str | Unset
        if isinstance(self.order_code, Unset):
            order_code = UNSET
        else:
            order_code = self.order_code

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        issue_id: None | str | Unset
        if isinstance(self.issue_id, Unset):
            issue_id = UNSET
        elif isinstance(self.issue_id, UUID):
            issue_id = str(self.issue_id)
        else:
            issue_id = self.issue_id

        configuration_label: None | str | Unset
        if isinstance(self.configuration_label, Unset):
            configuration_label = UNSET
        else:
            configuration_label = self.configuration_label


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if hold_id is not UNSET:
            field_dict["holdId"] = hold_id
        if state is not UNSET:
            field_dict["state"] = state
        if code is not UNSET:
            field_dict["code"] = code
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if lot_id is not UNSET:
            field_dict["lotId"] = lot_id
        if lot_no is not UNSET:
            field_dict["lotNo"] = lot_no
        if qty is not UNSET:
            field_dict["qty"] = qty
        if stock_qty is not UNSET:
            field_dict["stockQty"] = stock_qty
        if decidable_qty is not UNSET:
            field_dict["decidableQty"] = decidable_qty
        if sync_pending is not UNSET:
            field_dict["syncPending"] = sync_pending
        if sync_error is not UNSET:
            field_dict["syncError"] = sync_error
        if inspection_id is not UNSET:
            field_dict["inspectionId"] = inspection_id
        if plan_name is not UNSET:
            field_dict["planName"] = plan_name
        if result is not UNSET:
            field_dict["result"] = result
        if total_criteria is not UNSET:
            field_dict["totalCriteria"] = total_criteria
        if done_criteria is not UNSET:
            field_dict["doneCriteria"] = done_criteria
        if result_due_at is not UNSET:
            field_dict["resultDueAt"] = result_due_at
        if supplier_id is not UNSET:
            field_dict["supplierId"] = supplier_id
        if document_no is not UNSET:
            field_dict["documentNo"] = document_no
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if order_code is not UNSET:
            field_dict["orderCode"] = order_code
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if issue_id is not UNSET:
            field_dict["issueId"] = issue_id
        if configuration_label is not UNSET:
            field_dict["configurationLabel"] = configuration_label

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_hold_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                hold_id_type_0 = UUID(data)



                return hold_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        hold_id = _parse_hold_id(d.pop("holdId", UNSET))


        _state = d.pop("state", UNSET)
        state: HeldStockDtoState | Unset
        if isinstance(_state,  Unset):
            state = UNSET
        else:
            state = check_held_stock_dto_state(_state)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                branch_id_type_0 = UUID(data)



                return branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        branch_id = _parse_branch_id(d.pop("branchId", UNSET))


        _product_id = d.pop("productId", UNSET)
        product_id: UUID | Unset
        if isinstance(_product_id,  Unset):
            product_id = UNSET
        else:
            product_id = UUID(_product_id)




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


        def _parse_lot_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                lot_id_type_0 = UUID(data)



                return lot_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        lot_id = _parse_lot_id(d.pop("lotId", UNSET))


        def _parse_lot_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lot_no = _parse_lot_no(d.pop("lotNo", UNSET))


        qty = d.pop("qty", UNSET)

        stock_qty = d.pop("stockQty", UNSET)

        decidable_qty = d.pop("decidableQty", UNSET)

        sync_pending = d.pop("syncPending", UNSET)

        def _parse_sync_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sync_error = _parse_sync_error(d.pop("syncError", UNSET))


        def _parse_inspection_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                inspection_id_type_0 = UUID(data)



                return inspection_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        inspection_id = _parse_inspection_id(d.pop("inspectionId", UNSET))


        def _parse_plan_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        plan_name = _parse_plan_name(d.pop("planName", UNSET))


        _result = d.pop("result", UNSET)
        result: HeldStockDtoResult | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = check_held_stock_dto_result(_result)




        total_criteria = d.pop("totalCriteria", UNSET)

        done_criteria = d.pop("doneCriteria", UNSET)

        def _parse_result_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                result_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return result_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        result_due_at = _parse_result_due_at(d.pop("resultDueAt", UNSET))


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


        def _parse_document_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        document_no = _parse_document_no(d.pop("documentNo", UNSET))


        def _parse_order_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                order_id_type_0 = UUID(data)



                return order_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        order_id = _parse_order_id(d.pop("orderId", UNSET))


        def _parse_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_code = _parse_order_code(d.pop("orderCode", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_issue_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                issue_id_type_0 = UUID(data)



                return issue_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        issue_id = _parse_issue_id(d.pop("issueId", UNSET))


        def _parse_configuration_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        configuration_label = _parse_configuration_label(d.pop("configurationLabel", UNSET))


        held_stock_dto = cls(
            hold_id=hold_id,
            state=state,
            code=code,
            branch_id=branch_id,
            product_id=product_id,
            variant_id=variant_id,
            lot_id=lot_id,
            lot_no=lot_no,
            qty=qty,
            stock_qty=stock_qty,
            decidable_qty=decidable_qty,
            sync_pending=sync_pending,
            sync_error=sync_error,
            inspection_id=inspection_id,
            plan_name=plan_name,
            result=result,
            total_criteria=total_criteria,
            done_criteria=done_criteria,
            result_due_at=result_due_at,
            supplier_id=supplier_id,
            document_no=document_no,
            order_id=order_id,
            order_code=order_code,
            created_at=created_at,
            issue_id=issue_id,
            configuration_label=configuration_label,
        )

        return held_stock_dto

