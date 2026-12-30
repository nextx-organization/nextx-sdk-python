from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.mrp_settings_dto_auto_backorder import check_mrp_settings_dto_auto_backorder
from ..models.mrp_settings_dto_auto_backorder import MrpSettingsDtoAutoBackorder
from ..models.mrp_settings_dto_consumption_policy import check_mrp_settings_dto_consumption_policy
from ..models.mrp_settings_dto_consumption_policy import MrpSettingsDtoConsumptionPolicy
from ..models.mrp_settings_dto_lot_pick_rule import check_mrp_settings_dto_lot_pick_rule
from ..models.mrp_settings_dto_lot_pick_rule import MrpSettingsDtoLotPickRule
from ..models.mrp_settings_dto_release_shortage_policy import check_mrp_settings_dto_release_shortage_policy
from ..models.mrp_settings_dto_release_shortage_policy import MrpSettingsDtoReleaseShortagePolicy
from ..models.mrp_settings_dto_tool_release_policy import check_mrp_settings_dto_tool_release_policy
from ..models.mrp_settings_dto_tool_release_policy import MrpSettingsDtoToolReleasePolicy
from ..models.mrp_settings_dto_usage_level import check_mrp_settings_dto_usage_level
from ..models.mrp_settings_dto_usage_level import MrpSettingsDtoUsageLevel
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="MrpSettingsDto")



@_attrs_define
class MrpSettingsDto:
    

    workcenter_id: None | Unset | UUID = UNSET
    """ Id tổ sản xuất """
    consumption_policy: MrpSettingsDtoConsumptionPolicy | Unset = UNSET
    """ Khi dùng quá định mức: `BLOCK` chặn, `WARN_APPROVE` cảnh báo và chờ duyệt, `ALLOW` cho phép """
    overissue_tolerance_pct: float | Unset = UNSET
    """ Mức cho xuất vượt, % """
    use_wip_warehouse: bool | Unset = UNSET
    """ Dùng kho sản phẩm dở dang """
    auto_backorder: MrpSettingsDtoAutoBackorder | Unset = UNSET
    """ Tự tạo lệnh cho phần còn thiếu: `ASK` hỏi, `ALWAYS` luôn tạo, `NEVER` không tạo """
    numbering: None | str | Unset = UNSET
    """ Cách đánh số """
    require_issue_by_order: bool | Unset = UNSET
    """ Phải xuất vật tư theo lệnh """
    is_customized: bool | Unset = UNSET
    """ Đã chỉnh khác mặc định """
    pr_auto_approve_limit: float | None | Unset = UNSET
    """ Mức tự duyệt yêu cầu mua, VND """
    reserve_on_release: bool | Unset = UNSET
    """ Giữ vật tư khi phát lệnh """
    release_shortage_policy: MrpSettingsDtoReleaseShortagePolicy | Unset = UNSET
    """ Khi phát lệnh mà thiếu vật tư """
    auto_child_orders: bool | Unset = UNSET
    """ Tự tạo lệnh con """
    lot_pick_rule: MrpSettingsDtoLotPickRule | Unset = UNSET
    """ Cách chọn lô: `FEFO` hết hạn trước, `FIFO` nhập trước """
    min_shelf_life_days: int | Unset = UNSET
    """ Hạn dùng tối thiểu còn lại, ngày """
    lot_reason_required: bool | Unset = UNSET
    """ Đổi lô phải ghi lý do """
    usage_level: MrpSettingsDtoUsageLevel | Unset = UNSET
    """ Mức dùng: `SINGLE` một bước, `OPERATIONS` theo công đoạn, `FULL` đầy đủ """
    approver_id: None | Unset | UUID = UNSET
    """ Id người duyệt """
    defer_tolerance_days: int | Unset = UNSET
    excess_stock_days: int | Unset = UNSET
    cost_overhead_pct: float | Unset = UNSET
    """ Tỷ lệ chi phí chung, % """
    use_recipes: bool | Unset = UNSET
    """ Dùng công thức mẻ """
    tool_release_policy: MrpSettingsDtoToolReleasePolicy | Unset = UNSET
    """ Khi thiếu dụng cụ: `WARN` cảnh báo, `BLOCK` chặn """
    require_change_approval: bool | Unset = UNSET
    """ Thay đổi phải được duyệt """
    use_projects: bool | Unset = UNSET
    """ Dùng dự án """





    def to_dict(self) -> dict[str, Any]:
        workcenter_id: None | str | Unset
        if isinstance(self.workcenter_id, Unset):
            workcenter_id = UNSET
        elif isinstance(self.workcenter_id, UUID):
            workcenter_id = str(self.workcenter_id)
        else:
            workcenter_id = self.workcenter_id

        consumption_policy: str | Unset = UNSET
        if not isinstance(self.consumption_policy, Unset):
            consumption_policy = self.consumption_policy


        overissue_tolerance_pct = self.overissue_tolerance_pct

        use_wip_warehouse = self.use_wip_warehouse

        auto_backorder: str | Unset = UNSET
        if not isinstance(self.auto_backorder, Unset):
            auto_backorder = self.auto_backorder


        numbering: None | str | Unset
        if isinstance(self.numbering, Unset):
            numbering = UNSET
        else:
            numbering = self.numbering

        require_issue_by_order = self.require_issue_by_order

        is_customized = self.is_customized

        pr_auto_approve_limit: float | None | Unset
        if isinstance(self.pr_auto_approve_limit, Unset):
            pr_auto_approve_limit = UNSET
        else:
            pr_auto_approve_limit = self.pr_auto_approve_limit

        reserve_on_release = self.reserve_on_release

        release_shortage_policy: str | Unset = UNSET
        if not isinstance(self.release_shortage_policy, Unset):
            release_shortage_policy = self.release_shortage_policy


        auto_child_orders = self.auto_child_orders

        lot_pick_rule: str | Unset = UNSET
        if not isinstance(self.lot_pick_rule, Unset):
            lot_pick_rule = self.lot_pick_rule


        min_shelf_life_days = self.min_shelf_life_days

        lot_reason_required = self.lot_reason_required

        usage_level: str | Unset = UNSET
        if not isinstance(self.usage_level, Unset):
            usage_level = self.usage_level


        approver_id: None | str | Unset
        if isinstance(self.approver_id, Unset):
            approver_id = UNSET
        elif isinstance(self.approver_id, UUID):
            approver_id = str(self.approver_id)
        else:
            approver_id = self.approver_id

        defer_tolerance_days = self.defer_tolerance_days

        excess_stock_days = self.excess_stock_days

        cost_overhead_pct = self.cost_overhead_pct

        use_recipes = self.use_recipes

        tool_release_policy: str | Unset = UNSET
        if not isinstance(self.tool_release_policy, Unset):
            tool_release_policy = self.tool_release_policy


        require_change_approval = self.require_change_approval

        use_projects = self.use_projects


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if workcenter_id is not UNSET:
            field_dict["workcenterId"] = workcenter_id
        if consumption_policy is not UNSET:
            field_dict["consumptionPolicy"] = consumption_policy
        if overissue_tolerance_pct is not UNSET:
            field_dict["overissueTolerancePct"] = overissue_tolerance_pct
        if use_wip_warehouse is not UNSET:
            field_dict["useWipWarehouse"] = use_wip_warehouse
        if auto_backorder is not UNSET:
            field_dict["autoBackorder"] = auto_backorder
        if numbering is not UNSET:
            field_dict["numbering"] = numbering
        if require_issue_by_order is not UNSET:
            field_dict["requireIssueByOrder"] = require_issue_by_order
        if is_customized is not UNSET:
            field_dict["isCustomized"] = is_customized
        if pr_auto_approve_limit is not UNSET:
            field_dict["prAutoApproveLimit"] = pr_auto_approve_limit
        if reserve_on_release is not UNSET:
            field_dict["reserveOnRelease"] = reserve_on_release
        if release_shortage_policy is not UNSET:
            field_dict["releaseShortagePolicy"] = release_shortage_policy
        if auto_child_orders is not UNSET:
            field_dict["autoChildOrders"] = auto_child_orders
        if lot_pick_rule is not UNSET:
            field_dict["lotPickRule"] = lot_pick_rule
        if min_shelf_life_days is not UNSET:
            field_dict["minShelfLifeDays"] = min_shelf_life_days
        if lot_reason_required is not UNSET:
            field_dict["lotReasonRequired"] = lot_reason_required
        if usage_level is not UNSET:
            field_dict["usageLevel"] = usage_level
        if approver_id is not UNSET:
            field_dict["approverId"] = approver_id
        if defer_tolerance_days is not UNSET:
            field_dict["deferToleranceDays"] = defer_tolerance_days
        if excess_stock_days is not UNSET:
            field_dict["excessStockDays"] = excess_stock_days
        if cost_overhead_pct is not UNSET:
            field_dict["costOverheadPct"] = cost_overhead_pct
        if use_recipes is not UNSET:
            field_dict["useRecipes"] = use_recipes
        if tool_release_policy is not UNSET:
            field_dict["toolReleasePolicy"] = tool_release_policy
        if require_change_approval is not UNSET:
            field_dict["requireChangeApproval"] = require_change_approval
        if use_projects is not UNSET:
            field_dict["useProjects"] = use_projects

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_workcenter_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                workcenter_id_type_0 = UUID(data)



                return workcenter_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        workcenter_id = _parse_workcenter_id(d.pop("workcenterId", UNSET))


        _consumption_policy = d.pop("consumptionPolicy", UNSET)
        consumption_policy: MrpSettingsDtoConsumptionPolicy | Unset
        if isinstance(_consumption_policy,  Unset):
            consumption_policy = UNSET
        else:
            consumption_policy = check_mrp_settings_dto_consumption_policy(_consumption_policy)




        overissue_tolerance_pct = d.pop("overissueTolerancePct", UNSET)

        use_wip_warehouse = d.pop("useWipWarehouse", UNSET)

        _auto_backorder = d.pop("autoBackorder", UNSET)
        auto_backorder: MrpSettingsDtoAutoBackorder | Unset
        if isinstance(_auto_backorder,  Unset):
            auto_backorder = UNSET
        else:
            auto_backorder = check_mrp_settings_dto_auto_backorder(_auto_backorder)




        def _parse_numbering(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        numbering = _parse_numbering(d.pop("numbering", UNSET))


        require_issue_by_order = d.pop("requireIssueByOrder", UNSET)

        is_customized = d.pop("isCustomized", UNSET)

        def _parse_pr_auto_approve_limit(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        pr_auto_approve_limit = _parse_pr_auto_approve_limit(d.pop("prAutoApproveLimit", UNSET))


        reserve_on_release = d.pop("reserveOnRelease", UNSET)

        _release_shortage_policy = d.pop("releaseShortagePolicy", UNSET)
        release_shortage_policy: MrpSettingsDtoReleaseShortagePolicy | Unset
        if isinstance(_release_shortage_policy,  Unset):
            release_shortage_policy = UNSET
        else:
            release_shortage_policy = check_mrp_settings_dto_release_shortage_policy(_release_shortage_policy)




        auto_child_orders = d.pop("autoChildOrders", UNSET)

        _lot_pick_rule = d.pop("lotPickRule", UNSET)
        lot_pick_rule: MrpSettingsDtoLotPickRule | Unset
        if isinstance(_lot_pick_rule,  Unset):
            lot_pick_rule = UNSET
        else:
            lot_pick_rule = check_mrp_settings_dto_lot_pick_rule(_lot_pick_rule)




        min_shelf_life_days = d.pop("minShelfLifeDays", UNSET)

        lot_reason_required = d.pop("lotReasonRequired", UNSET)

        _usage_level = d.pop("usageLevel", UNSET)
        usage_level: MrpSettingsDtoUsageLevel | Unset
        if isinstance(_usage_level,  Unset):
            usage_level = UNSET
        else:
            usage_level = check_mrp_settings_dto_usage_level(_usage_level)




        def _parse_approver_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approver_id_type_0 = UUID(data)



                return approver_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        approver_id = _parse_approver_id(d.pop("approverId", UNSET))


        defer_tolerance_days = d.pop("deferToleranceDays", UNSET)

        excess_stock_days = d.pop("excessStockDays", UNSET)

        cost_overhead_pct = d.pop("costOverheadPct", UNSET)

        use_recipes = d.pop("useRecipes", UNSET)

        _tool_release_policy = d.pop("toolReleasePolicy", UNSET)
        tool_release_policy: MrpSettingsDtoToolReleasePolicy | Unset
        if isinstance(_tool_release_policy,  Unset):
            tool_release_policy = UNSET
        else:
            tool_release_policy = check_mrp_settings_dto_tool_release_policy(_tool_release_policy)




        require_change_approval = d.pop("requireChangeApproval", UNSET)

        use_projects = d.pop("useProjects", UNSET)

        mrp_settings_dto = cls(
            workcenter_id=workcenter_id,
            consumption_policy=consumption_policy,
            overissue_tolerance_pct=overissue_tolerance_pct,
            use_wip_warehouse=use_wip_warehouse,
            auto_backorder=auto_backorder,
            numbering=numbering,
            require_issue_by_order=require_issue_by_order,
            is_customized=is_customized,
            pr_auto_approve_limit=pr_auto_approve_limit,
            reserve_on_release=reserve_on_release,
            release_shortage_policy=release_shortage_policy,
            auto_child_orders=auto_child_orders,
            lot_pick_rule=lot_pick_rule,
            min_shelf_life_days=min_shelf_life_days,
            lot_reason_required=lot_reason_required,
            usage_level=usage_level,
            approver_id=approver_id,
            defer_tolerance_days=defer_tolerance_days,
            excess_stock_days=excess_stock_days,
            cost_overhead_pct=cost_overhead_pct,
            use_recipes=use_recipes,
            tool_release_policy=tool_release_policy,
            require_change_approval=require_change_approval,
            use_projects=use_projects,
        )

        return mrp_settings_dto

