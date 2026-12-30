from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.kanban_loop_dto_supply import check_kanban_loop_dto_supply
from ..models.kanban_loop_dto_supply import KanbanLoopDtoSupply
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.kanban_card_dto import KanbanCardDto





T = TypeVar("T", bound="KanbanLoopDto")



@_attrs_define
class KanbanLoopDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    station_id: UUID | Unset = UNSET
    """ Id trạm làm việc """
    workcenter_id: UUID | Unset = UNSET
    """ Id tổ sản xuất """
    supply: KanbanLoopDtoSupply | Unset = UNSET
    """ Cách bổ sung hàng: `WAREHOUSE` lấy từ kho, `MAKE` sản xuất, `BUY` mua """
    card_count: int | Unset = UNSET
    """ Số thẻ của vòng """
    bin_qty: float | Unset = UNSET
    """ Số lượng mỗi thẻ """
    replenish_hours: int | Unset = UNSET
    """ Thời gian bổ sung, giờ """
    safety_pct: float | Unset = UNSET
    """ Phần dự phòng, % """
    from_warehouse_id: None | Unset | UUID = UNSET
    """ Id kho cấp hàng """
    supply_workcenter_id: None | Unset | UUID = UNSET
    """ Id tổ sản xuất cấp hàng """
    supplier_id: None | Unset | UUID = UNSET
    """ Id nhà cung cấp """
    supplier_name: None | str | Unset = UNSET
    """ Tên nhà cung cấp """
    auto_move: bool | Unset = UNSET
    """ `true` khi tự chuyển hàng lúc thẻ báo hết """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    daily_usage: float | Unset = UNSET
    """ Mức dùng mỗi ngày """
    suggested_cards: int | None | Unset = UNSET
    """ Số thẻ gợi ý theo mức dùng, `null` khi chưa có số liệu """
    avg_replenish_hours: float | None | Unset = UNSET
    """ Thời gian bổ sung trung bình 10 lần gần nhất, giờ """
    also_planned: bool | Unset = UNSET
    """ `true` khi MRP cũng đang đề xuất thêm mặt hàng này """
    cards: list[KanbanCardDto] | None | Unset = UNSET
    """ Các thẻ của vòng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.kanban_card_dto import KanbanCardDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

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

        station_id: str | Unset = UNSET
        if not isinstance(self.station_id, Unset):
            station_id = str(self.station_id)

        workcenter_id: str | Unset = UNSET
        if not isinstance(self.workcenter_id, Unset):
            workcenter_id = str(self.workcenter_id)

        supply: str | Unset = UNSET
        if not isinstance(self.supply, Unset):
            supply = self.supply


        card_count = self.card_count

        bin_qty = self.bin_qty

        replenish_hours = self.replenish_hours

        safety_pct = self.safety_pct

        from_warehouse_id: None | str | Unset
        if isinstance(self.from_warehouse_id, Unset):
            from_warehouse_id = UNSET
        elif isinstance(self.from_warehouse_id, UUID):
            from_warehouse_id = str(self.from_warehouse_id)
        else:
            from_warehouse_id = self.from_warehouse_id

        supply_workcenter_id: None | str | Unset
        if isinstance(self.supply_workcenter_id, Unset):
            supply_workcenter_id = UNSET
        elif isinstance(self.supply_workcenter_id, UUID):
            supply_workcenter_id = str(self.supply_workcenter_id)
        else:
            supply_workcenter_id = self.supply_workcenter_id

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

        auto_move = self.auto_move

        is_active = self.is_active

        daily_usage = self.daily_usage

        suggested_cards: int | None | Unset
        if isinstance(self.suggested_cards, Unset):
            suggested_cards = UNSET
        else:
            suggested_cards = self.suggested_cards

        avg_replenish_hours: float | None | Unset
        if isinstance(self.avg_replenish_hours, Unset):
            avg_replenish_hours = UNSET
        else:
            avg_replenish_hours = self.avg_replenish_hours

        also_planned = self.also_planned

        cards: list[dict[str, Any]] | None | Unset
        if isinstance(self.cards, Unset):
            cards = UNSET
        elif isinstance(self.cards, list):
            cards = []
            for cards_type_0_item_data in self.cards:
                cards_type_0_item = cards_type_0_item_data.to_dict()
                cards.append(cards_type_0_item)


        else:
            cards = self.cards


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if station_id is not UNSET:
            field_dict["stationId"] = station_id
        if workcenter_id is not UNSET:
            field_dict["workcenterId"] = workcenter_id
        if supply is not UNSET:
            field_dict["supply"] = supply
        if card_count is not UNSET:
            field_dict["cardCount"] = card_count
        if bin_qty is not UNSET:
            field_dict["binQty"] = bin_qty
        if replenish_hours is not UNSET:
            field_dict["replenishHours"] = replenish_hours
        if safety_pct is not UNSET:
            field_dict["safetyPct"] = safety_pct
        if from_warehouse_id is not UNSET:
            field_dict["fromWarehouseId"] = from_warehouse_id
        if supply_workcenter_id is not UNSET:
            field_dict["supplyWorkcenterId"] = supply_workcenter_id
        if supplier_id is not UNSET:
            field_dict["supplierId"] = supplier_id
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if auto_move is not UNSET:
            field_dict["autoMove"] = auto_move
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if daily_usage is not UNSET:
            field_dict["dailyUsage"] = daily_usage
        if suggested_cards is not UNSET:
            field_dict["suggestedCards"] = suggested_cards
        if avg_replenish_hours is not UNSET:
            field_dict["avgReplenishHours"] = avg_replenish_hours
        if also_planned is not UNSET:
            field_dict["alsoPlanned"] = also_planned
        if cards is not UNSET:
            field_dict["cards"] = cards

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kanban_card_dto import KanbanCardDto # noqa: PLC0415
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


        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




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


        _station_id = d.pop("stationId", UNSET)
        station_id: UUID | Unset
        if isinstance(_station_id,  Unset):
            station_id = UNSET
        else:
            station_id = UUID(_station_id)




        _workcenter_id = d.pop("workcenterId", UNSET)
        workcenter_id: UUID | Unset
        if isinstance(_workcenter_id,  Unset):
            workcenter_id = UNSET
        else:
            workcenter_id = UUID(_workcenter_id)




        _supply = d.pop("supply", UNSET)
        supply: KanbanLoopDtoSupply | Unset
        if isinstance(_supply,  Unset):
            supply = UNSET
        else:
            supply = check_kanban_loop_dto_supply(_supply)




        card_count = d.pop("cardCount", UNSET)

        bin_qty = d.pop("binQty", UNSET)

        replenish_hours = d.pop("replenishHours", UNSET)

        safety_pct = d.pop("safetyPct", UNSET)

        def _parse_from_warehouse_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                from_warehouse_id_type_0 = UUID(data)



                return from_warehouse_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        from_warehouse_id = _parse_from_warehouse_id(d.pop("fromWarehouseId", UNSET))


        def _parse_supply_workcenter_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                supply_workcenter_id_type_0 = UUID(data)



                return supply_workcenter_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        supply_workcenter_id = _parse_supply_workcenter_id(d.pop("supplyWorkcenterId", UNSET))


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


        auto_move = d.pop("autoMove", UNSET)

        is_active = d.pop("isActive", UNSET)

        daily_usage = d.pop("dailyUsage", UNSET)

        def _parse_suggested_cards(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        suggested_cards = _parse_suggested_cards(d.pop("suggestedCards", UNSET))


        def _parse_avg_replenish_hours(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        avg_replenish_hours = _parse_avg_replenish_hours(d.pop("avgReplenishHours", UNSET))


        also_planned = d.pop("alsoPlanned", UNSET)

        def _parse_cards(data: object) -> list[KanbanCardDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                cards_type_0 = []
                _cards_type_0 = data
                for cards_type_0_item_data in (_cards_type_0):
                    cards_type_0_item = KanbanCardDto.from_dict(cards_type_0_item_data)



                    cards_type_0.append(cards_type_0_item)

                return cards_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[KanbanCardDto] | None | Unset, data)

        cards = _parse_cards(d.pop("cards", UNSET))


        kanban_loop_dto = cls(
            id=id,
            code=code,
            branch_id=branch_id,
            product_id=product_id,
            variant_id=variant_id,
            station_id=station_id,
            workcenter_id=workcenter_id,
            supply=supply,
            card_count=card_count,
            bin_qty=bin_qty,
            replenish_hours=replenish_hours,
            safety_pct=safety_pct,
            from_warehouse_id=from_warehouse_id,
            supply_workcenter_id=supply_workcenter_id,
            supplier_id=supplier_id,
            supplier_name=supplier_name,
            auto_move=auto_move,
            is_active=is_active,
            daily_usage=daily_usage,
            suggested_cards=suggested_cards,
            avg_replenish_hours=avg_replenish_hours,
            also_planned=also_planned,
            cards=cards,
        )

        return kanban_loop_dto

