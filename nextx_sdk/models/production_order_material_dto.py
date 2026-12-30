from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.production_order_material_dto_issue_method import check_production_order_material_dto_issue_method
from ..models.production_order_material_dto_issue_method import ProductionOrderMaterialDtoIssueMethod
from ..models.production_order_material_dto_kind import check_production_order_material_dto_kind
from ..models.production_order_material_dto_kind import ProductionOrderMaterialDtoKind
from ..models.production_order_material_dto_policy_override import check_production_order_material_dto_policy_override
from ..models.production_order_material_dto_policy_override import ProductionOrderMaterialDtoPolicyOverride
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.material_recipe import MaterialRecipe





T = TypeVar("T", bound="ProductionOrderMaterialDto")



@_attrs_define
class ProductionOrderMaterialDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    component_id: UUID | Unset = UNSET
    """ Id thành phần """
    component_variant_id: None | Unset | UUID = UNSET
    """ Id biến thể thành phần """
    bom_qty: float | Unset = UNSET
    """ Số theo định mức """
    required_qty: float | Unset = UNSET
    """ Số cần """
    issued_qty: float | Unset = UNSET
    """ Số đã xuất """
    returned_qty: float | Unset = UNSET
    """ Số đã trả lại """
    consumed_qty: float | Unset = UNSET
    """ Số đã dùng """
    reserved_qty: float | Unset = UNSET
    """ Số đã giữ """
    variance_qty: float | Unset = UNSET
    """ Số chênh lệch """
    warehouse_id: None | Unset | UUID = UNSET
    """ Id kho """
    policy_override: ProductionOrderMaterialDtoPolicyOverride | Unset = UNSET
    issue_method: ProductionOrderMaterialDtoIssueMethod | Unset = UNSET
    """ Cách xuất vật tư """
    staged_qty: float | Unset = UNSET
    """ Số đã đưa ra xưởng """
    operation_no: int | None | Unset = UNSET
    """ Số công đoạn """
    phase: int | None | Unset = UNSET
    """ Giai đoạn """
    recipe: MaterialRecipe | Unset = UNSET
    kind: ProductionOrderMaterialDtoKind | Unset = UNSET
    """ Loại """





    def to_dict(self) -> dict[str, Any]:
        from ..models.material_recipe import MaterialRecipe # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        component_id: str | Unset = UNSET
        if not isinstance(self.component_id, Unset):
            component_id = str(self.component_id)

        component_variant_id: None | str | Unset
        if isinstance(self.component_variant_id, Unset):
            component_variant_id = UNSET
        elif isinstance(self.component_variant_id, UUID):
            component_variant_id = str(self.component_variant_id)
        else:
            component_variant_id = self.component_variant_id

        bom_qty = self.bom_qty

        required_qty = self.required_qty

        issued_qty = self.issued_qty

        returned_qty = self.returned_qty

        consumed_qty = self.consumed_qty

        reserved_qty = self.reserved_qty

        variance_qty = self.variance_qty

        warehouse_id: None | str | Unset
        if isinstance(self.warehouse_id, Unset):
            warehouse_id = UNSET
        elif isinstance(self.warehouse_id, UUID):
            warehouse_id = str(self.warehouse_id)
        else:
            warehouse_id = self.warehouse_id

        policy_override: str | Unset = UNSET
        if not isinstance(self.policy_override, Unset):
            policy_override = self.policy_override


        issue_method: str | Unset = UNSET
        if not isinstance(self.issue_method, Unset):
            issue_method = self.issue_method


        staged_qty = self.staged_qty

        operation_no: int | None | Unset
        if isinstance(self.operation_no, Unset):
            operation_no = UNSET
        else:
            operation_no = self.operation_no

        phase: int | None | Unset
        if isinstance(self.phase, Unset):
            phase = UNSET
        else:
            phase = self.phase

        recipe: dict[str, Any] | Unset = UNSET
        if not isinstance(self.recipe, Unset):
            recipe = self.recipe.to_dict()

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind



        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if component_id is not UNSET:
            field_dict["componentId"] = component_id
        if component_variant_id is not UNSET:
            field_dict["componentVariantId"] = component_variant_id
        if bom_qty is not UNSET:
            field_dict["bomQty"] = bom_qty
        if required_qty is not UNSET:
            field_dict["requiredQty"] = required_qty
        if issued_qty is not UNSET:
            field_dict["issuedQty"] = issued_qty
        if returned_qty is not UNSET:
            field_dict["returnedQty"] = returned_qty
        if consumed_qty is not UNSET:
            field_dict["consumedQty"] = consumed_qty
        if reserved_qty is not UNSET:
            field_dict["reservedQty"] = reserved_qty
        if variance_qty is not UNSET:
            field_dict["varianceQty"] = variance_qty
        if warehouse_id is not UNSET:
            field_dict["warehouseId"] = warehouse_id
        if policy_override is not UNSET:
            field_dict["policyOverride"] = policy_override
        if issue_method is not UNSET:
            field_dict["issueMethod"] = issue_method
        if staged_qty is not UNSET:
            field_dict["stagedQty"] = staged_qty
        if operation_no is not UNSET:
            field_dict["operationNo"] = operation_no
        if phase is not UNSET:
            field_dict["phase"] = phase
        if recipe is not UNSET:
            field_dict["recipe"] = recipe
        if kind is not UNSET:
            field_dict["kind"] = kind

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.material_recipe import MaterialRecipe # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _component_id = d.pop("componentId", UNSET)
        component_id: UUID | Unset
        if isinstance(_component_id,  Unset):
            component_id = UNSET
        else:
            component_id = UUID(_component_id)




        def _parse_component_variant_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                component_variant_id_type_0 = UUID(data)



                return component_variant_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        component_variant_id = _parse_component_variant_id(d.pop("componentVariantId", UNSET))


        bom_qty = d.pop("bomQty", UNSET)

        required_qty = d.pop("requiredQty", UNSET)

        issued_qty = d.pop("issuedQty", UNSET)

        returned_qty = d.pop("returnedQty", UNSET)

        consumed_qty = d.pop("consumedQty", UNSET)

        reserved_qty = d.pop("reservedQty", UNSET)

        variance_qty = d.pop("varianceQty", UNSET)

        def _parse_warehouse_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                warehouse_id_type_0 = UUID(data)



                return warehouse_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        warehouse_id = _parse_warehouse_id(d.pop("warehouseId", UNSET))


        _policy_override = d.pop("policyOverride", UNSET)
        policy_override: ProductionOrderMaterialDtoPolicyOverride | Unset
        if isinstance(_policy_override,  Unset):
            policy_override = UNSET
        else:
            policy_override = check_production_order_material_dto_policy_override(_policy_override)




        _issue_method = d.pop("issueMethod", UNSET)
        issue_method: ProductionOrderMaterialDtoIssueMethod | Unset
        if isinstance(_issue_method,  Unset):
            issue_method = UNSET
        else:
            issue_method = check_production_order_material_dto_issue_method(_issue_method)




        staged_qty = d.pop("stagedQty", UNSET)

        def _parse_operation_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        operation_no = _parse_operation_no(d.pop("operationNo", UNSET))


        def _parse_phase(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        phase = _parse_phase(d.pop("phase", UNSET))


        _recipe = d.pop("recipe", UNSET)
        recipe: MaterialRecipe | Unset
        if isinstance(_recipe,  Unset):
            recipe = UNSET
        else:
            recipe = MaterialRecipe.from_dict(_recipe)




        _kind = d.pop("kind", UNSET)
        kind: ProductionOrderMaterialDtoKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = check_production_order_material_dto_kind(_kind)




        production_order_material_dto = cls(
            id=id,
            component_id=component_id,
            component_variant_id=component_variant_id,
            bom_qty=bom_qty,
            required_qty=required_qty,
            issued_qty=issued_qty,
            returned_qty=returned_qty,
            consumed_qty=consumed_qty,
            reserved_qty=reserved_qty,
            variance_qty=variance_qty,
            warehouse_id=warehouse_id,
            policy_override=policy_override,
            issue_method=issue_method,
            staged_qty=staged_qty,
            operation_no=operation_no,
            phase=phase,
            recipe=recipe,
            kind=kind,
        )

        return production_order_material_dto

