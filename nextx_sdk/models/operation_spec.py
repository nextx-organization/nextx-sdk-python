from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.operation_spec_confirm_mode import check_operation_spec_confirm_mode
from ..models.operation_spec_confirm_mode import OperationSpecConfirmMode
from ..models.operation_spec_kind import check_operation_spec_kind
from ..models.operation_spec_kind import OperationSpecKind
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.operation_tool import OperationTool





T = TypeVar("T", bound="OperationSpec")



@_attrs_define
class OperationSpec:
    

    operation_no: int
    """ Số thứ tự công đoạn """
    name: None | str
    """ Tên """
    kind: OperationSpecKind | Unset = UNSET
    """ Loại """
    station_id: None | Unset | UUID = UNSET
    """ Id trạm làm việc """
    setup_minutes: float | Unset = UNSET
    """ Số phút chuẩn bị """
    machine_minutes: float | Unset = UNSET
    """ Số phút máy chạy """
    labor_minutes: float | Unset = UNSET
    """ Số phút người làm """
    wait_minutes: float | Unset = UNSET
    """ Số phút chờ """
    scrap_pct: float | Unset = UNSET
    """ Tỷ lệ hao hụt, % """
    confirm_mode: OperationSpecConfirmMode | Unset = UNSET
    """ Cách báo xong: `REQUIRED` phải báo, `MILESTONE` báo ở đây thì các công đoạn trước tự xong, `AUTO` tự xong,
    `NONE` không báo """
    alternative_of_no: int | None | Unset = UNSET
    """ Là phương án thay cho công đoạn số này """
    parallel_with_no: int | None | Unset = UNSET
    """ Làm song song với công đoạn số này """
    instructions: None | str | Unset = UNSET
    """ Hướng dẫn thao tác """
    supplier_id: None | Unset | UUID = UNSET
    """ Id nhà cung cấp """
    supplier_name: None | str | Unset = UNSET
    """ Tên nhà cung cấp """
    unit_price: float | None | Unset = UNSET
    """ Đơn giá, VND """
    lead_time_days: int | None | Unset = UNSET
    """ Số ngày gia công ngoài """
    tools: list[OperationTool] | None | Unset = UNSET
    """ Khuôn, dao hoặc đồ gá cần dùng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.operation_tool import OperationTool # noqa: PLC0415
        operation_no = self.operation_no

        name: None | str
        name = self.name

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind


        station_id: None | str | Unset
        if isinstance(self.station_id, Unset):
            station_id = UNSET
        elif isinstance(self.station_id, UUID):
            station_id = str(self.station_id)
        else:
            station_id = self.station_id

        setup_minutes = self.setup_minutes

        machine_minutes = self.machine_minutes

        labor_minutes = self.labor_minutes

        wait_minutes = self.wait_minutes

        scrap_pct = self.scrap_pct

        confirm_mode: str | Unset = UNSET
        if not isinstance(self.confirm_mode, Unset):
            confirm_mode = self.confirm_mode


        alternative_of_no: int | None | Unset
        if isinstance(self.alternative_of_no, Unset):
            alternative_of_no = UNSET
        else:
            alternative_of_no = self.alternative_of_no

        parallel_with_no: int | None | Unset
        if isinstance(self.parallel_with_no, Unset):
            parallel_with_no = UNSET
        else:
            parallel_with_no = self.parallel_with_no

        instructions: None | str | Unset
        if isinstance(self.instructions, Unset):
            instructions = UNSET
        else:
            instructions = self.instructions

        supplier_id: None | str | Unset
        if isinstance(self.supplier_id, Unset):
            supplier_id = UNSET
        elif isinstance(self.supplier_id, UUID):
            supplier_id = str(self.supplier_id)
        else:
            supplier_id = self.supplier_id

        supplier_name: None | str | Unset
        if isinstance(self.supplier_name, Unset):
            supplier_name = UNSET
        else:
            supplier_name = self.supplier_name

        unit_price: float | None | Unset
        if isinstance(self.unit_price, Unset):
            unit_price = UNSET
        else:
            unit_price = self.unit_price

        lead_time_days: int | None | Unset
        if isinstance(self.lead_time_days, Unset):
            lead_time_days = UNSET
        else:
            lead_time_days = self.lead_time_days

        tools: list[dict[str, Any]] | None | Unset
        if isinstance(self.tools, Unset):
            tools = UNSET
        elif isinstance(self.tools, list):
            tools = []
            for tools_type_0_item_data in self.tools:
                tools_type_0_item = tools_type_0_item_data.to_dict()
                tools.append(tools_type_0_item)


        else:
            tools = self.tools


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "operationNo": operation_no,
            "name": name,
        })
        if kind is not UNSET:
            field_dict["kind"] = kind
        if station_id is not UNSET:
            field_dict["stationId"] = station_id
        if setup_minutes is not UNSET:
            field_dict["setupMinutes"] = setup_minutes
        if machine_minutes is not UNSET:
            field_dict["machineMinutes"] = machine_minutes
        if labor_minutes is not UNSET:
            field_dict["laborMinutes"] = labor_minutes
        if wait_minutes is not UNSET:
            field_dict["waitMinutes"] = wait_minutes
        if scrap_pct is not UNSET:
            field_dict["scrapPct"] = scrap_pct
        if confirm_mode is not UNSET:
            field_dict["confirmMode"] = confirm_mode
        if alternative_of_no is not UNSET:
            field_dict["alternativeOfNo"] = alternative_of_no
        if parallel_with_no is not UNSET:
            field_dict["parallelWithNo"] = parallel_with_no
        if instructions is not UNSET:
            field_dict["instructions"] = instructions
        if supplier_id is not UNSET:
            field_dict["supplierId"] = supplier_id
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if lead_time_days is not UNSET:
            field_dict["leadTimeDays"] = lead_time_days
        if tools is not UNSET:
            field_dict["tools"] = tools

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.operation_tool import OperationTool # noqa: PLC0415
        d = dict(src_dict)
        operation_no = d.pop("operationNo")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        _kind = d.pop("kind", UNSET)
        kind: OperationSpecKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = check_operation_spec_kind(_kind)




        def _parse_station_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                station_id_type_0 = UUID(data)



                return station_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        station_id = _parse_station_id(d.pop("stationId", UNSET))


        setup_minutes = d.pop("setupMinutes", UNSET)

        machine_minutes = d.pop("machineMinutes", UNSET)

        labor_minutes = d.pop("laborMinutes", UNSET)

        wait_minutes = d.pop("waitMinutes", UNSET)

        scrap_pct = d.pop("scrapPct", UNSET)

        _confirm_mode = d.pop("confirmMode", UNSET)
        confirm_mode: OperationSpecConfirmMode | Unset
        if isinstance(_confirm_mode,  Unset):
            confirm_mode = UNSET
        else:
            confirm_mode = check_operation_spec_confirm_mode(_confirm_mode)




        def _parse_alternative_of_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        alternative_of_no = _parse_alternative_of_no(d.pop("alternativeOfNo", UNSET))


        def _parse_parallel_with_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        parallel_with_no = _parse_parallel_with_no(d.pop("parallelWithNo", UNSET))


        def _parse_instructions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instructions = _parse_instructions(d.pop("instructions", UNSET))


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


        def _parse_supplier_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        supplier_name = _parse_supplier_name(d.pop("supplierName", UNSET))


        def _parse_unit_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        unit_price = _parse_unit_price(d.pop("unitPrice", UNSET))


        def _parse_lead_time_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lead_time_days = _parse_lead_time_days(d.pop("leadTimeDays", UNSET))


        def _parse_tools(data: object) -> list[OperationTool] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tools_type_0 = []
                _tools_type_0 = data
                for tools_type_0_item_data in (_tools_type_0):
                    tools_type_0_item = OperationTool.from_dict(tools_type_0_item_data)



                    tools_type_0.append(tools_type_0_item)

                return tools_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OperationTool] | None | Unset, data)

        tools = _parse_tools(d.pop("tools", UNSET))


        operation_spec = cls(
            operation_no=operation_no,
            name=name,
            kind=kind,
            station_id=station_id,
            setup_minutes=setup_minutes,
            machine_minutes=machine_minutes,
            labor_minutes=labor_minutes,
            wait_minutes=wait_minutes,
            scrap_pct=scrap_pct,
            confirm_mode=confirm_mode,
            alternative_of_no=alternative_of_no,
            parallel_with_no=parallel_with_no,
            instructions=instructions,
            supplier_id=supplier_id,
            supplier_name=supplier_name,
            unit_price=unit_price,
            lead_time_days=lead_time_days,
            tools=tools,
        )

        return operation_spec

