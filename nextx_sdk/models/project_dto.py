from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.project_dto_status import check_project_dto_status
from ..models.project_dto_status import ProjectDtoStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.project_cost_dto import ProjectCostDto
  from ..models.project_item_dto import ProjectItemDto
  from ..models.project_order_dto import ProjectOrderDto
  from ..models.project_purchase_dto import ProjectPurchaseDto
  from ..models.project_stock_dto import ProjectStockDto





T = TypeVar("T", bound="ProjectDto")



@_attrs_define
class ProjectDto:
    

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
    contract_no: None | str | Unset = UNSET
    """ Số hợp đồng """
    contract_value: float | None | Unset = UNSET
    """ Giá trị hợp đồng, VND; `null` khi khoá thiếu quyền `mrp.cost.view` """
    start_on: datetime.date | None | Unset = UNSET
    """ Ngày bắt đầu """
    due_on: datetime.date | None | Unset = UNSET
    """ Hạn hoàn thành """
    late_days: int | Unset = UNSET
    """ Số ngày trễ """
    manager_id: None | Unset | UUID = UNSET
    """ Id người quản lý """
    status: ProjectDtoStatus | Unset = UNSET
    """ Trạng thái """
    finished_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hoàn tất """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    progress_pct: float | Unset = UNSET
    """ Tiến độ, % """
    estimated_amount: float | None | Unset = UNSET
    """ Chi phí dự kiến, VND; `null` khi khoá thiếu quyền `mrp.cost.view` """
    actual_amount: float | None | Unset = UNSET
    """ Chi phí thực tế, VND; `null` khi khoá thiếu quyền `mrp.cost.view` """
    committed_amount: float | None | Unset = UNSET
    """ Tiền hàng đã đặt mua riêng, VND; `null` khi khoá thiếu quyền `mrp.cost.view` """
    shared_actual_amount: float | None | Unset = UNSET
    """ Chi phí chung không thuộc hạng mục nào, VND """
    items: list[ProjectItemDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    shared_orders: list[ProjectOrderDto] | None | Unset = UNSET
    """ Các lệnh sản xuất dùng chung cho cả dự án """
    purchases: list[ProjectPurchaseDto] | None | Unset = UNSET
    """ Hàng mua riêng cho dự án """
    stock: list[ProjectStockDto] | None | Unset = UNSET
    """ Hàng của dự án đang có trong kho """
    purchases_known: bool | Unset = UNSET
    """ `false` khi chưa lấy được số hàng đã về """
    costs: list[ProjectCostDto] | None | Unset = UNSET
    """ Các khoản chi ghi tay, `null` khi khoá thiếu quyền `mrp.cost.view` """
    cost_warnings: list[str] | None | Unset = UNSET
    """ Lý do chi phí thực tế còn là tạm tính """
    can_see_money: bool | Unset = UNSET
    """ `true` khi khoá xem được số tiền của dự án """





    def to_dict(self) -> dict[str, Any]:
        from ..models.project_cost_dto import ProjectCostDto # noqa: PLC0415
        from ..models.project_item_dto import ProjectItemDto # noqa: PLC0415
        from ..models.project_order_dto import ProjectOrderDto # noqa: PLC0415
        from ..models.project_purchase_dto import ProjectPurchaseDto # noqa: PLC0415
        from ..models.project_stock_dto import ProjectStockDto # noqa: PLC0415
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

        contract_no: None | str | Unset
        if isinstance(self.contract_no, Unset):
            contract_no = UNSET
        else:
            contract_no = self.contract_no

        contract_value: float | None | Unset
        if isinstance(self.contract_value, Unset):
            contract_value = UNSET
        else:
            contract_value = self.contract_value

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

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        finished_at: None | str | Unset
        if isinstance(self.finished_at, Unset):
            finished_at = UNSET
        elif isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        progress_pct = self.progress_pct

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

        shared_actual_amount: float | None | Unset
        if isinstance(self.shared_actual_amount, Unset):
            shared_actual_amount = UNSET
        else:
            shared_actual_amount = self.shared_actual_amount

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

        shared_orders: list[dict[str, Any]] | None | Unset
        if isinstance(self.shared_orders, Unset):
            shared_orders = UNSET
        elif isinstance(self.shared_orders, list):
            shared_orders = []
            for shared_orders_type_0_item_data in self.shared_orders:
                shared_orders_type_0_item = shared_orders_type_0_item_data.to_dict()
                shared_orders.append(shared_orders_type_0_item)


        else:
            shared_orders = self.shared_orders

        purchases: list[dict[str, Any]] | None | Unset
        if isinstance(self.purchases, Unset):
            purchases = UNSET
        elif isinstance(self.purchases, list):
            purchases = []
            for purchases_type_0_item_data in self.purchases:
                purchases_type_0_item = purchases_type_0_item_data.to_dict()
                purchases.append(purchases_type_0_item)


        else:
            purchases = self.purchases

        stock: list[dict[str, Any]] | None | Unset
        if isinstance(self.stock, Unset):
            stock = UNSET
        elif isinstance(self.stock, list):
            stock = []
            for stock_type_0_item_data in self.stock:
                stock_type_0_item = stock_type_0_item_data.to_dict()
                stock.append(stock_type_0_item)


        else:
            stock = self.stock

        purchases_known = self.purchases_known

        costs: list[dict[str, Any]] | None | Unset
        if isinstance(self.costs, Unset):
            costs = UNSET
        elif isinstance(self.costs, list):
            costs = []
            for costs_type_0_item_data in self.costs:
                costs_type_0_item = costs_type_0_item_data.to_dict()
                costs.append(costs_type_0_item)


        else:
            costs = self.costs

        cost_warnings: list[str] | None | Unset
        if isinstance(self.cost_warnings, Unset):
            cost_warnings = UNSET
        elif isinstance(self.cost_warnings, list):
            cost_warnings = self.cost_warnings


        else:
            cost_warnings = self.cost_warnings

        can_see_money = self.can_see_money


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
        if contract_no is not UNSET:
            field_dict["contractNo"] = contract_no
        if contract_value is not UNSET:
            field_dict["contractValue"] = contract_value
        if start_on is not UNSET:
            field_dict["startOn"] = start_on
        if due_on is not UNSET:
            field_dict["dueOn"] = due_on
        if late_days is not UNSET:
            field_dict["lateDays"] = late_days
        if manager_id is not UNSET:
            field_dict["managerId"] = manager_id
        if status is not UNSET:
            field_dict["status"] = status
        if finished_at is not UNSET:
            field_dict["finishedAt"] = finished_at
        if note is not UNSET:
            field_dict["note"] = note
        if progress_pct is not UNSET:
            field_dict["progressPct"] = progress_pct
        if estimated_amount is not UNSET:
            field_dict["estimatedAmount"] = estimated_amount
        if actual_amount is not UNSET:
            field_dict["actualAmount"] = actual_amount
        if committed_amount is not UNSET:
            field_dict["committedAmount"] = committed_amount
        if shared_actual_amount is not UNSET:
            field_dict["sharedActualAmount"] = shared_actual_amount
        if items is not UNSET:
            field_dict["items"] = items
        if shared_orders is not UNSET:
            field_dict["sharedOrders"] = shared_orders
        if purchases is not UNSET:
            field_dict["purchases"] = purchases
        if stock is not UNSET:
            field_dict["stock"] = stock
        if purchases_known is not UNSET:
            field_dict["purchasesKnown"] = purchases_known
        if costs is not UNSET:
            field_dict["costs"] = costs
        if cost_warnings is not UNSET:
            field_dict["costWarnings"] = cost_warnings
        if can_see_money is not UNSET:
            field_dict["canSeeMoney"] = can_see_money

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.project_cost_dto import ProjectCostDto # noqa: PLC0415
        from ..models.project_item_dto import ProjectItemDto # noqa: PLC0415
        from ..models.project_order_dto import ProjectOrderDto # noqa: PLC0415
        from ..models.project_purchase_dto import ProjectPurchaseDto # noqa: PLC0415
        from ..models.project_stock_dto import ProjectStockDto # noqa: PLC0415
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


        def _parse_contract_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_no = _parse_contract_no(d.pop("contractNo", UNSET))


        def _parse_contract_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        contract_value = _parse_contract_value(d.pop("contractValue", UNSET))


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


        _status = d.pop("status", UNSET)
        status: ProjectDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_project_dto_status(_status)




        def _parse_finished_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = datetime.datetime.fromisoformat(data)



                return finished_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        finished_at = _parse_finished_at(d.pop("finishedAt", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        progress_pct = d.pop("progressPct", UNSET)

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


        def _parse_shared_actual_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        shared_actual_amount = _parse_shared_actual_amount(d.pop("sharedActualAmount", UNSET))


        def _parse_items(data: object) -> list[ProjectItemDto] | None | Unset:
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
                    items_type_0_item = ProjectItemDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProjectItemDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        def _parse_shared_orders(data: object) -> list[ProjectOrderDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                shared_orders_type_0 = []
                _shared_orders_type_0 = data
                for shared_orders_type_0_item_data in (_shared_orders_type_0):
                    shared_orders_type_0_item = ProjectOrderDto.from_dict(shared_orders_type_0_item_data)



                    shared_orders_type_0.append(shared_orders_type_0_item)

                return shared_orders_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProjectOrderDto] | None | Unset, data)

        shared_orders = _parse_shared_orders(d.pop("sharedOrders", UNSET))


        def _parse_purchases(data: object) -> list[ProjectPurchaseDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                purchases_type_0 = []
                _purchases_type_0 = data
                for purchases_type_0_item_data in (_purchases_type_0):
                    purchases_type_0_item = ProjectPurchaseDto.from_dict(purchases_type_0_item_data)



                    purchases_type_0.append(purchases_type_0_item)

                return purchases_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProjectPurchaseDto] | None | Unset, data)

        purchases = _parse_purchases(d.pop("purchases", UNSET))


        def _parse_stock(data: object) -> list[ProjectStockDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                stock_type_0 = []
                _stock_type_0 = data
                for stock_type_0_item_data in (_stock_type_0):
                    stock_type_0_item = ProjectStockDto.from_dict(stock_type_0_item_data)



                    stock_type_0.append(stock_type_0_item)

                return stock_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProjectStockDto] | None | Unset, data)

        stock = _parse_stock(d.pop("stock", UNSET))


        purchases_known = d.pop("purchasesKnown", UNSET)

        def _parse_costs(data: object) -> list[ProjectCostDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                costs_type_0 = []
                _costs_type_0 = data
                for costs_type_0_item_data in (_costs_type_0):
                    costs_type_0_item = ProjectCostDto.from_dict(costs_type_0_item_data)



                    costs_type_0.append(costs_type_0_item)

                return costs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProjectCostDto] | None | Unset, data)

        costs = _parse_costs(d.pop("costs", UNSET))


        def _parse_cost_warnings(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cost_warnings_type_0 = cast(list[str], data)

                return cost_warnings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        cost_warnings = _parse_cost_warnings(d.pop("costWarnings", UNSET))


        can_see_money = d.pop("canSeeMoney", UNSET)

        project_dto = cls(
            id=id,
            code=code,
            name=name,
            branch_id=branch_id,
            customer_id=customer_id,
            customer_name=customer_name,
            sales_order_id=sales_order_id,
            sales_order_code=sales_order_code,
            contract_no=contract_no,
            contract_value=contract_value,
            start_on=start_on,
            due_on=due_on,
            late_days=late_days,
            manager_id=manager_id,
            status=status,
            finished_at=finished_at,
            note=note,
            progress_pct=progress_pct,
            estimated_amount=estimated_amount,
            actual_amount=actual_amount,
            committed_amount=committed_amount,
            shared_actual_amount=shared_actual_amount,
            items=items,
            shared_orders=shared_orders,
            purchases=purchases,
            stock=stock,
            purchases_known=purchases_known,
            costs=costs,
            cost_warnings=cost_warnings,
            can_see_money=can_see_money,
        )

        return project_dto

