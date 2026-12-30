from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.project_summary_dto_status import check_project_summary_dto_status
from ..models.project_summary_dto_status import ProjectSummaryDtoStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="ProjectSummaryDto")



@_attrs_define
class ProjectSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    customer_id: None | Unset | UUID = UNSET
    """ Id khách hàng """
    customer_name: None | str | Unset = UNSET
    """ Tên khách hàng """
    sales_order_id: None | Unset | UUID = UNSET
    """ Id đơn bán hàng """
    sales_order_code: None | str | Unset = UNSET
    """ Mã đơn bán hàng """
    status: ProjectSummaryDtoStatus | Unset = UNSET
    """ Trạng thái """
    start_on: datetime.date | None | Unset = UNSET
    """ Ngày bắt đầu """
    due_on: datetime.date | None | Unset = UNSET
    """ Hạn hoàn thành """
    late_days: int | Unset = UNSET
    """ Số ngày trễ """
    manager_id: None | Unset | UUID = UNSET
    """ Id người quản lý """
    item_count: int | Unset = UNSET
    """ Số hạng mục """
    open_orders: int | Unset = UNSET
    """ Số lệnh chưa xong """
    progress_pct: float | Unset = UNSET
    """ Tiến độ, % """
    contract_value: float | None | Unset = UNSET
    """ Giá trị hợp đồng, VND; `null` khi khoá thiếu quyền `mrp.cost.view` """
    estimated_amount: float | None | Unset = UNSET
    """ Chi phí dự kiến, VND; `null` khi khoá thiếu quyền `mrp.cost.view` """





    def to_dict(self) -> dict[str, Any]:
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

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        customer_id: None | str | Unset
        if isinstance(self.customer_id, Unset):
            customer_id = UNSET
        elif isinstance(self.customer_id, UUID):
            customer_id = str(self.customer_id)
        else:
            customer_id = self.customer_id

        customer_name: None | str | Unset
        if isinstance(self.customer_name, Unset):
            customer_name = UNSET
        else:
            customer_name = self.customer_name

        sales_order_id: None | str | Unset
        if isinstance(self.sales_order_id, Unset):
            sales_order_id = UNSET
        elif isinstance(self.sales_order_id, UUID):
            sales_order_id = str(self.sales_order_id)
        else:
            sales_order_id = self.sales_order_id

        sales_order_code: None | str | Unset
        if isinstance(self.sales_order_code, Unset):
            sales_order_code = UNSET
        else:
            sales_order_code = self.sales_order_code

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        start_on: None | str | Unset
        if isinstance(self.start_on, Unset):
            start_on = UNSET
        elif isinstance(self.start_on, datetime.date):
            start_on = self.start_on.isoformat()
        else:
            start_on = self.start_on

        due_on: None | str | Unset
        if isinstance(self.due_on, Unset):
            due_on = UNSET
        elif isinstance(self.due_on, datetime.date):
            due_on = self.due_on.isoformat()
        else:
            due_on = self.due_on

        late_days = self.late_days

        manager_id: None | str | Unset
        if isinstance(self.manager_id, Unset):
            manager_id = UNSET
        elif isinstance(self.manager_id, UUID):
            manager_id = str(self.manager_id)
        else:
            manager_id = self.manager_id

        item_count = self.item_count

        open_orders = self.open_orders

        progress_pct = self.progress_pct

        contract_value: float | None | Unset
        if isinstance(self.contract_value, Unset):
            contract_value = UNSET
        else:
            contract_value = self.contract_value

        estimated_amount: float | None | Unset
        if isinstance(self.estimated_amount, Unset):
            estimated_amount = UNSET
        else:
            estimated_amount = self.estimated_amount


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if customer_id is not UNSET:
            field_dict["customerId"] = customer_id
        if customer_name is not UNSET:
            field_dict["customerName"] = customer_name
        if sales_order_id is not UNSET:
            field_dict["salesOrderId"] = sales_order_id
        if sales_order_code is not UNSET:
            field_dict["salesOrderCode"] = sales_order_code
        if status is not UNSET:
            field_dict["status"] = status
        if start_on is not UNSET:
            field_dict["startOn"] = start_on
        if due_on is not UNSET:
            field_dict["dueOn"] = due_on
        if late_days is not UNSET:
            field_dict["lateDays"] = late_days
        if manager_id is not UNSET:
            field_dict["managerId"] = manager_id
        if item_count is not UNSET:
            field_dict["itemCount"] = item_count
        if open_orders is not UNSET:
            field_dict["openOrders"] = open_orders
        if progress_pct is not UNSET:
            field_dict["progressPct"] = progress_pct
        if contract_value is not UNSET:
            field_dict["contractValue"] = contract_value
        if estimated_amount is not UNSET:
            field_dict["estimatedAmount"] = estimated_amount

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


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        def _parse_customer_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                customer_id_type_0 = UUID(data)



                return customer_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        customer_id = _parse_customer_id(d.pop("customerId", UNSET))


        def _parse_customer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_name = _parse_customer_name(d.pop("customerName", UNSET))


        def _parse_sales_order_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sales_order_id_type_0 = UUID(data)



                return sales_order_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        sales_order_id = _parse_sales_order_id(d.pop("salesOrderId", UNSET))


        def _parse_sales_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sales_order_code = _parse_sales_order_code(d.pop("salesOrderCode", UNSET))


        _status = d.pop("status", UNSET)
        status: ProjectSummaryDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_project_summary_dto_status(_status)




        def _parse_start_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_on_type_0 = datetime.date.fromisoformat(data)



                return start_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_on = _parse_start_on(d.pop("startOn", UNSET))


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


        late_days = d.pop("lateDays", UNSET)

        def _parse_manager_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                manager_id_type_0 = UUID(data)



                return manager_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        manager_id = _parse_manager_id(d.pop("managerId", UNSET))


        item_count = d.pop("itemCount", UNSET)

        open_orders = d.pop("openOrders", UNSET)

        progress_pct = d.pop("progressPct", UNSET)

        def _parse_contract_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        contract_value = _parse_contract_value(d.pop("contractValue", UNSET))


        def _parse_estimated_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        estimated_amount = _parse_estimated_amount(d.pop("estimatedAmount", UNSET))


        project_summary_dto = cls(
            id=id,
            code=code,
            name=name,
            branch_id=branch_id,
            customer_id=customer_id,
            customer_name=customer_name,
            sales_order_id=sales_order_id,
            sales_order_code=sales_order_code,
            status=status,
            start_on=start_on,
            due_on=due_on,
            late_days=late_days,
            manager_id=manager_id,
            item_count=item_count,
            open_orders=open_orders,
            progress_pct=progress_pct,
            contract_value=contract_value,
            estimated_amount=estimated_amount,
        )

        return project_summary_dto

