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
  from ..models.branch_manager import BranchManager





T = TypeVar("T", bound="LeadAssignmentSettingsDto")



@_attrs_define
class LeadAssignmentSettingsDto:
    

    enabled: bool | Unset = UNSET
    assign_on_create: bool | Unset = UNSET
    assign_on_import: bool | Unset = UNSET
    account_match: bool | Unset = UNSET
    presence_aware: bool | Unset = UNSET
    sla_reassign: bool | Unset = UNSET
    notify_on_assign: bool | Unset = UNSET
    team_routing_mode: None | str | Unset = UNSET
    default_team_id: None | Unset | UUID = UNSET
    default_max_leads_per_user: int | None | Unset = UNSET
    sla_default_enabled: bool | Unset = UNSET
    sla_default_remind_minutes: int | None | Unset = UNSET
    sla_default_warn_minutes: int | None | Unset = UNSET
    sla_default_recall_minutes: int | None | Unset = UNSET
    sla_default_escalation_user_ids: list[UUID] | None | Unset = UNSET
    sla_default_interaction_types: None | str | Unset = UNSET
    sla_default_business_hours_only: bool | Unset = UNSET
    sla_default_work_start: None | str | Unset = UNSET
    sla_default_work_end: None | str | Unset = UNSET
    sla_default_work_days: int | None | Unset = UNSET
    notify_on_new_lead: bool | Unset = UNSET
    new_lead_notify_user_ids: list[UUID] | None | Unset = UNSET
    sla_default_enabled_at: datetime.datetime | None | Unset = UNSET
    routing_by_door: bool | Unset = UNSET
    chat_via_distribution: bool | Unset = UNSET
    owner_from_reply_claim: bool | Unset = UNSET
    sla_warn_managers: bool | Unset = UNSET
    sla_queue_when_exhausted: bool | Unset = UNSET
    default_chat_owner_mode: None | str | Unset = UNSET
    default_target_user_ids: list[UUID] | None | Unset = UNSET
    default_target_user_weights: list[int] | None | Unset = UNSET
    hold_max_days: int | None | Unset = UNSET
    hold_remind_days: int | None | Unset = UNSET
    sla_keep_owner_when_no_one: bool | Unset = UNSET
    sla_skip_recalled_owners: bool | Unset = UNSET
    manual_create_self_assign: bool | Unset = UNSET
    sla_break_start: None | str | Unset = UNSET
    sla_break_end: None | str | Unset = UNSET
    sla_saturday_end: None | str | Unset = UNSET
    max_waiting_first_contact: int | None | Unset = UNSET
    block_manual_when_full: bool | Unset = UNSET
    require_reassign_reason: bool | Unset = UNSET
    sla_handover_to_teams: bool | Unset = UNSET
    sla_leader_remind_minutes: int | None | Unset = UNSET
    sla_leader_recall_minutes: int | None | Unset = UNSET
    care_warn_working_days: int | None | Unset = UNSET
    care_recall_working_days: int | None | Unset = UNSET
    pause_max_days: int | None | Unset = UNSET
    pause_leader_times: int | Unset = UNSET
    demo_due_working_days: int | None | Unset = UNSET
    demo_extend_max_days: int | Unset = UNSET
    branch_managers: list[BranchManager] | None | Unset = UNSET
    manager_remind_minutes: int | None | Unset = UNSET
    manager_auto_assign_minutes: int | None | Unset = UNSET
    sla_require_result: bool | Unset = UNSET
    owner_from_chat_transfer: bool | Unset = UNSET
    late_branch_action: None | str | Unset = UNSET
    owner_from_gym_contract: bool | Unset = UNSET
    sla_include_no_phone: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.branch_manager import BranchManager # noqa: PLC0415
        enabled = self.enabled

        assign_on_create = self.assign_on_create

        assign_on_import = self.assign_on_import

        account_match = self.account_match

        presence_aware = self.presence_aware

        sla_reassign = self.sla_reassign

        notify_on_assign = self.notify_on_assign

        team_routing_mode: None | str | Unset
        if isinstance(self.team_routing_mode, Unset):
            team_routing_mode = UNSET
        else:
            team_routing_mode = self.team_routing_mode

        default_team_id: None | str | Unset
        if isinstance(self.default_team_id, Unset):
            default_team_id = UNSET
        elif isinstance(self.default_team_id, UUID):
            default_team_id = str(self.default_team_id)
        else:
            default_team_id = self.default_team_id

        default_max_leads_per_user: int | None | Unset
        if isinstance(self.default_max_leads_per_user, Unset):
            default_max_leads_per_user = UNSET
        else:
            default_max_leads_per_user = self.default_max_leads_per_user

        sla_default_enabled = self.sla_default_enabled

        sla_default_remind_minutes: int | None | Unset
        if isinstance(self.sla_default_remind_minutes, Unset):
            sla_default_remind_minutes = UNSET
        else:
            sla_default_remind_minutes = self.sla_default_remind_minutes

        sla_default_warn_minutes: int | None | Unset
        if isinstance(self.sla_default_warn_minutes, Unset):
            sla_default_warn_minutes = UNSET
        else:
            sla_default_warn_minutes = self.sla_default_warn_minutes

        sla_default_recall_minutes: int | None | Unset
        if isinstance(self.sla_default_recall_minutes, Unset):
            sla_default_recall_minutes = UNSET
        else:
            sla_default_recall_minutes = self.sla_default_recall_minutes

        sla_default_escalation_user_ids: list[str] | None | Unset
        if isinstance(self.sla_default_escalation_user_ids, Unset):
            sla_default_escalation_user_ids = UNSET
        elif isinstance(self.sla_default_escalation_user_ids, list):
            sla_default_escalation_user_ids = []
            for sla_default_escalation_user_ids_type_0_item_data in self.sla_default_escalation_user_ids:
                sla_default_escalation_user_ids_type_0_item = str(sla_default_escalation_user_ids_type_0_item_data)
                sla_default_escalation_user_ids.append(sla_default_escalation_user_ids_type_0_item)


        else:
            sla_default_escalation_user_ids = self.sla_default_escalation_user_ids

        sla_default_interaction_types: None | str | Unset
        if isinstance(self.sla_default_interaction_types, Unset):
            sla_default_interaction_types = UNSET
        else:
            sla_default_interaction_types = self.sla_default_interaction_types

        sla_default_business_hours_only = self.sla_default_business_hours_only

        sla_default_work_start: None | str | Unset
        if isinstance(self.sla_default_work_start, Unset):
            sla_default_work_start = UNSET
        else:
            sla_default_work_start = self.sla_default_work_start

        sla_default_work_end: None | str | Unset
        if isinstance(self.sla_default_work_end, Unset):
            sla_default_work_end = UNSET
        else:
            sla_default_work_end = self.sla_default_work_end

        sla_default_work_days: int | None | Unset
        if isinstance(self.sla_default_work_days, Unset):
            sla_default_work_days = UNSET
        else:
            sla_default_work_days = self.sla_default_work_days

        notify_on_new_lead = self.notify_on_new_lead

        new_lead_notify_user_ids: list[str] | None | Unset
        if isinstance(self.new_lead_notify_user_ids, Unset):
            new_lead_notify_user_ids = UNSET
        elif isinstance(self.new_lead_notify_user_ids, list):
            new_lead_notify_user_ids = []
            for new_lead_notify_user_ids_type_0_item_data in self.new_lead_notify_user_ids:
                new_lead_notify_user_ids_type_0_item = str(new_lead_notify_user_ids_type_0_item_data)
                new_lead_notify_user_ids.append(new_lead_notify_user_ids_type_0_item)


        else:
            new_lead_notify_user_ids = self.new_lead_notify_user_ids

        sla_default_enabled_at: None | str | Unset
        if isinstance(self.sla_default_enabled_at, Unset):
            sla_default_enabled_at = UNSET
        elif isinstance(self.sla_default_enabled_at, datetime.datetime):
            sla_default_enabled_at = self.sla_default_enabled_at.isoformat()
        else:
            sla_default_enabled_at = self.sla_default_enabled_at

        routing_by_door = self.routing_by_door

        chat_via_distribution = self.chat_via_distribution

        owner_from_reply_claim = self.owner_from_reply_claim

        sla_warn_managers = self.sla_warn_managers

        sla_queue_when_exhausted = self.sla_queue_when_exhausted

        default_chat_owner_mode: None | str | Unset
        if isinstance(self.default_chat_owner_mode, Unset):
            default_chat_owner_mode = UNSET
        else:
            default_chat_owner_mode = self.default_chat_owner_mode

        default_target_user_ids: list[str] | None | Unset
        if isinstance(self.default_target_user_ids, Unset):
            default_target_user_ids = UNSET
        elif isinstance(self.default_target_user_ids, list):
            default_target_user_ids = []
            for default_target_user_ids_type_0_item_data in self.default_target_user_ids:
                default_target_user_ids_type_0_item = str(default_target_user_ids_type_0_item_data)
                default_target_user_ids.append(default_target_user_ids_type_0_item)


        else:
            default_target_user_ids = self.default_target_user_ids

        default_target_user_weights: list[int] | None | Unset
        if isinstance(self.default_target_user_weights, Unset):
            default_target_user_weights = UNSET
        elif isinstance(self.default_target_user_weights, list):
            default_target_user_weights = self.default_target_user_weights


        else:
            default_target_user_weights = self.default_target_user_weights

        hold_max_days: int | None | Unset
        if isinstance(self.hold_max_days, Unset):
            hold_max_days = UNSET
        else:
            hold_max_days = self.hold_max_days

        hold_remind_days: int | None | Unset
        if isinstance(self.hold_remind_days, Unset):
            hold_remind_days = UNSET
        else:
            hold_remind_days = self.hold_remind_days

        sla_keep_owner_when_no_one = self.sla_keep_owner_when_no_one

        sla_skip_recalled_owners = self.sla_skip_recalled_owners

        manual_create_self_assign = self.manual_create_self_assign

        sla_break_start: None | str | Unset
        if isinstance(self.sla_break_start, Unset):
            sla_break_start = UNSET
        else:
            sla_break_start = self.sla_break_start

        sla_break_end: None | str | Unset
        if isinstance(self.sla_break_end, Unset):
            sla_break_end = UNSET
        else:
            sla_break_end = self.sla_break_end

        sla_saturday_end: None | str | Unset
        if isinstance(self.sla_saturday_end, Unset):
            sla_saturday_end = UNSET
        else:
            sla_saturday_end = self.sla_saturday_end

        max_waiting_first_contact: int | None | Unset
        if isinstance(self.max_waiting_first_contact, Unset):
            max_waiting_first_contact = UNSET
        else:
            max_waiting_first_contact = self.max_waiting_first_contact

        block_manual_when_full = self.block_manual_when_full

        require_reassign_reason = self.require_reassign_reason

        sla_handover_to_teams = self.sla_handover_to_teams

        sla_leader_remind_minutes: int | None | Unset
        if isinstance(self.sla_leader_remind_minutes, Unset):
            sla_leader_remind_minutes = UNSET
        else:
            sla_leader_remind_minutes = self.sla_leader_remind_minutes

        sla_leader_recall_minutes: int | None | Unset
        if isinstance(self.sla_leader_recall_minutes, Unset):
            sla_leader_recall_minutes = UNSET
        else:
            sla_leader_recall_minutes = self.sla_leader_recall_minutes

        care_warn_working_days: int | None | Unset
        if isinstance(self.care_warn_working_days, Unset):
            care_warn_working_days = UNSET
        else:
            care_warn_working_days = self.care_warn_working_days

        care_recall_working_days: int | None | Unset
        if isinstance(self.care_recall_working_days, Unset):
            care_recall_working_days = UNSET
        else:
            care_recall_working_days = self.care_recall_working_days

        pause_max_days: int | None | Unset
        if isinstance(self.pause_max_days, Unset):
            pause_max_days = UNSET
        else:
            pause_max_days = self.pause_max_days

        pause_leader_times = self.pause_leader_times

        demo_due_working_days: int | None | Unset
        if isinstance(self.demo_due_working_days, Unset):
            demo_due_working_days = UNSET
        else:
            demo_due_working_days = self.demo_due_working_days

        demo_extend_max_days = self.demo_extend_max_days

        branch_managers: list[dict[str, Any]] | None | Unset
        if isinstance(self.branch_managers, Unset):
            branch_managers = UNSET
        elif isinstance(self.branch_managers, list):
            branch_managers = []
            for branch_managers_type_0_item_data in self.branch_managers:
                branch_managers_type_0_item = branch_managers_type_0_item_data.to_dict()
                branch_managers.append(branch_managers_type_0_item)


        else:
            branch_managers = self.branch_managers

        manager_remind_minutes: int | None | Unset
        if isinstance(self.manager_remind_minutes, Unset):
            manager_remind_minutes = UNSET
        else:
            manager_remind_minutes = self.manager_remind_minutes

        manager_auto_assign_minutes: int | None | Unset
        if isinstance(self.manager_auto_assign_minutes, Unset):
            manager_auto_assign_minutes = UNSET
        else:
            manager_auto_assign_minutes = self.manager_auto_assign_minutes

        sla_require_result = self.sla_require_result

        owner_from_chat_transfer = self.owner_from_chat_transfer

        late_branch_action: None | str | Unset
        if isinstance(self.late_branch_action, Unset):
            late_branch_action = UNSET
        else:
            late_branch_action = self.late_branch_action

        owner_from_gym_contract = self.owner_from_gym_contract

        sla_include_no_phone = self.sla_include_no_phone


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if assign_on_create is not UNSET:
            field_dict["assignOnCreate"] = assign_on_create
        if assign_on_import is not UNSET:
            field_dict["assignOnImport"] = assign_on_import
        if account_match is not UNSET:
            field_dict["accountMatch"] = account_match
        if presence_aware is not UNSET:
            field_dict["presenceAware"] = presence_aware
        if sla_reassign is not UNSET:
            field_dict["slaReassign"] = sla_reassign
        if notify_on_assign is not UNSET:
            field_dict["notifyOnAssign"] = notify_on_assign
        if team_routing_mode is not UNSET:
            field_dict["teamRoutingMode"] = team_routing_mode
        if default_team_id is not UNSET:
            field_dict["defaultTeamId"] = default_team_id
        if default_max_leads_per_user is not UNSET:
            field_dict["defaultMaxLeadsPerUser"] = default_max_leads_per_user
        if sla_default_enabled is not UNSET:
            field_dict["slaDefaultEnabled"] = sla_default_enabled
        if sla_default_remind_minutes is not UNSET:
            field_dict["slaDefaultRemindMinutes"] = sla_default_remind_minutes
        if sla_default_warn_minutes is not UNSET:
            field_dict["slaDefaultWarnMinutes"] = sla_default_warn_minutes
        if sla_default_recall_minutes is not UNSET:
            field_dict["slaDefaultRecallMinutes"] = sla_default_recall_minutes
        if sla_default_escalation_user_ids is not UNSET:
            field_dict["slaDefaultEscalationUserIds"] = sla_default_escalation_user_ids
        if sla_default_interaction_types is not UNSET:
            field_dict["slaDefaultInteractionTypes"] = sla_default_interaction_types
        if sla_default_business_hours_only is not UNSET:
            field_dict["slaDefaultBusinessHoursOnly"] = sla_default_business_hours_only
        if sla_default_work_start is not UNSET:
            field_dict["slaDefaultWorkStart"] = sla_default_work_start
        if sla_default_work_end is not UNSET:
            field_dict["slaDefaultWorkEnd"] = sla_default_work_end
        if sla_default_work_days is not UNSET:
            field_dict["slaDefaultWorkDays"] = sla_default_work_days
        if notify_on_new_lead is not UNSET:
            field_dict["notifyOnNewLead"] = notify_on_new_lead
        if new_lead_notify_user_ids is not UNSET:
            field_dict["newLeadNotifyUserIds"] = new_lead_notify_user_ids
        if sla_default_enabled_at is not UNSET:
            field_dict["slaDefaultEnabledAt"] = sla_default_enabled_at
        if routing_by_door is not UNSET:
            field_dict["routingByDoor"] = routing_by_door
        if chat_via_distribution is not UNSET:
            field_dict["chatViaDistribution"] = chat_via_distribution
        if owner_from_reply_claim is not UNSET:
            field_dict["ownerFromReplyClaim"] = owner_from_reply_claim
        if sla_warn_managers is not UNSET:
            field_dict["slaWarnManagers"] = sla_warn_managers
        if sla_queue_when_exhausted is not UNSET:
            field_dict["slaQueueWhenExhausted"] = sla_queue_when_exhausted
        if default_chat_owner_mode is not UNSET:
            field_dict["defaultChatOwnerMode"] = default_chat_owner_mode
        if default_target_user_ids is not UNSET:
            field_dict["defaultTargetUserIds"] = default_target_user_ids
        if default_target_user_weights is not UNSET:
            field_dict["defaultTargetUserWeights"] = default_target_user_weights
        if hold_max_days is not UNSET:
            field_dict["holdMaxDays"] = hold_max_days
        if hold_remind_days is not UNSET:
            field_dict["holdRemindDays"] = hold_remind_days
        if sla_keep_owner_when_no_one is not UNSET:
            field_dict["slaKeepOwnerWhenNoOne"] = sla_keep_owner_when_no_one
        if sla_skip_recalled_owners is not UNSET:
            field_dict["slaSkipRecalledOwners"] = sla_skip_recalled_owners
        if manual_create_self_assign is not UNSET:
            field_dict["manualCreateSelfAssign"] = manual_create_self_assign
        if sla_break_start is not UNSET:
            field_dict["slaBreakStart"] = sla_break_start
        if sla_break_end is not UNSET:
            field_dict["slaBreakEnd"] = sla_break_end
        if sla_saturday_end is not UNSET:
            field_dict["slaSaturdayEnd"] = sla_saturday_end
        if max_waiting_first_contact is not UNSET:
            field_dict["maxWaitingFirstContact"] = max_waiting_first_contact
        if block_manual_when_full is not UNSET:
            field_dict["blockManualWhenFull"] = block_manual_when_full
        if require_reassign_reason is not UNSET:
            field_dict["requireReassignReason"] = require_reassign_reason
        if sla_handover_to_teams is not UNSET:
            field_dict["slaHandoverToTeams"] = sla_handover_to_teams
        if sla_leader_remind_minutes is not UNSET:
            field_dict["slaLeaderRemindMinutes"] = sla_leader_remind_minutes
        if sla_leader_recall_minutes is not UNSET:
            field_dict["slaLeaderRecallMinutes"] = sla_leader_recall_minutes
        if care_warn_working_days is not UNSET:
            field_dict["careWarnWorkingDays"] = care_warn_working_days
        if care_recall_working_days is not UNSET:
            field_dict["careRecallWorkingDays"] = care_recall_working_days
        if pause_max_days is not UNSET:
            field_dict["pauseMaxDays"] = pause_max_days
        if pause_leader_times is not UNSET:
            field_dict["pauseLeaderTimes"] = pause_leader_times
        if demo_due_working_days is not UNSET:
            field_dict["demoDueWorkingDays"] = demo_due_working_days
        if demo_extend_max_days is not UNSET:
            field_dict["demoExtendMaxDays"] = demo_extend_max_days
        if branch_managers is not UNSET:
            field_dict["branchManagers"] = branch_managers
        if manager_remind_minutes is not UNSET:
            field_dict["managerRemindMinutes"] = manager_remind_minutes
        if manager_auto_assign_minutes is not UNSET:
            field_dict["managerAutoAssignMinutes"] = manager_auto_assign_minutes
        if sla_require_result is not UNSET:
            field_dict["slaRequireResult"] = sla_require_result
        if owner_from_chat_transfer is not UNSET:
            field_dict["ownerFromChatTransfer"] = owner_from_chat_transfer
        if late_branch_action is not UNSET:
            field_dict["lateBranchAction"] = late_branch_action
        if owner_from_gym_contract is not UNSET:
            field_dict["ownerFromGymContract"] = owner_from_gym_contract
        if sla_include_no_phone is not UNSET:
            field_dict["slaIncludeNoPhone"] = sla_include_no_phone

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.branch_manager import BranchManager # noqa: PLC0415
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        assign_on_create = d.pop("assignOnCreate", UNSET)

        assign_on_import = d.pop("assignOnImport", UNSET)

        account_match = d.pop("accountMatch", UNSET)

        presence_aware = d.pop("presenceAware", UNSET)

        sla_reassign = d.pop("slaReassign", UNSET)

        notify_on_assign = d.pop("notifyOnAssign", UNSET)

        def _parse_team_routing_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_routing_mode = _parse_team_routing_mode(d.pop("teamRoutingMode", UNSET))


        def _parse_default_team_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                default_team_id_type_0 = UUID(data)



                return default_team_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        default_team_id = _parse_default_team_id(d.pop("defaultTeamId", UNSET))


        def _parse_default_max_leads_per_user(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_max_leads_per_user = _parse_default_max_leads_per_user(d.pop("defaultMaxLeadsPerUser", UNSET))


        sla_default_enabled = d.pop("slaDefaultEnabled", UNSET)

        def _parse_sla_default_remind_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sla_default_remind_minutes = _parse_sla_default_remind_minutes(d.pop("slaDefaultRemindMinutes", UNSET))


        def _parse_sla_default_warn_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sla_default_warn_minutes = _parse_sla_default_warn_minutes(d.pop("slaDefaultWarnMinutes", UNSET))


        def _parse_sla_default_recall_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sla_default_recall_minutes = _parse_sla_default_recall_minutes(d.pop("slaDefaultRecallMinutes", UNSET))


        def _parse_sla_default_escalation_user_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sla_default_escalation_user_ids_type_0 = []
                _sla_default_escalation_user_ids_type_0 = data
                for sla_default_escalation_user_ids_type_0_item_data in (_sla_default_escalation_user_ids_type_0):
                    sla_default_escalation_user_ids_type_0_item = UUID(sla_default_escalation_user_ids_type_0_item_data)



                    sla_default_escalation_user_ids_type_0.append(sla_default_escalation_user_ids_type_0_item)

                return sla_default_escalation_user_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        sla_default_escalation_user_ids = _parse_sla_default_escalation_user_ids(d.pop("slaDefaultEscalationUserIds", UNSET))


        def _parse_sla_default_interaction_types(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sla_default_interaction_types = _parse_sla_default_interaction_types(d.pop("slaDefaultInteractionTypes", UNSET))


        sla_default_business_hours_only = d.pop("slaDefaultBusinessHoursOnly", UNSET)

        def _parse_sla_default_work_start(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sla_default_work_start = _parse_sla_default_work_start(d.pop("slaDefaultWorkStart", UNSET))


        def _parse_sla_default_work_end(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sla_default_work_end = _parse_sla_default_work_end(d.pop("slaDefaultWorkEnd", UNSET))


        def _parse_sla_default_work_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sla_default_work_days = _parse_sla_default_work_days(d.pop("slaDefaultWorkDays", UNSET))


        notify_on_new_lead = d.pop("notifyOnNewLead", UNSET)

        def _parse_new_lead_notify_user_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                new_lead_notify_user_ids_type_0 = []
                _new_lead_notify_user_ids_type_0 = data
                for new_lead_notify_user_ids_type_0_item_data in (_new_lead_notify_user_ids_type_0):
                    new_lead_notify_user_ids_type_0_item = UUID(new_lead_notify_user_ids_type_0_item_data)



                    new_lead_notify_user_ids_type_0.append(new_lead_notify_user_ids_type_0_item)

                return new_lead_notify_user_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        new_lead_notify_user_ids = _parse_new_lead_notify_user_ids(d.pop("newLeadNotifyUserIds", UNSET))


        def _parse_sla_default_enabled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sla_default_enabled_at_type_0 = datetime.datetime.fromisoformat(data)



                return sla_default_enabled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        sla_default_enabled_at = _parse_sla_default_enabled_at(d.pop("slaDefaultEnabledAt", UNSET))


        routing_by_door = d.pop("routingByDoor", UNSET)

        chat_via_distribution = d.pop("chatViaDistribution", UNSET)

        owner_from_reply_claim = d.pop("ownerFromReplyClaim", UNSET)

        sla_warn_managers = d.pop("slaWarnManagers", UNSET)

        sla_queue_when_exhausted = d.pop("slaQueueWhenExhausted", UNSET)

        def _parse_default_chat_owner_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_chat_owner_mode = _parse_default_chat_owner_mode(d.pop("defaultChatOwnerMode", UNSET))


        def _parse_default_target_user_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                default_target_user_ids_type_0 = []
                _default_target_user_ids_type_0 = data
                for default_target_user_ids_type_0_item_data in (_default_target_user_ids_type_0):
                    default_target_user_ids_type_0_item = UUID(default_target_user_ids_type_0_item_data)



                    default_target_user_ids_type_0.append(default_target_user_ids_type_0_item)

                return default_target_user_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        default_target_user_ids = _parse_default_target_user_ids(d.pop("defaultTargetUserIds", UNSET))


        def _parse_default_target_user_weights(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                default_target_user_weights_type_0 = cast(list[int], data)

                return default_target_user_weights_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        default_target_user_weights = _parse_default_target_user_weights(d.pop("defaultTargetUserWeights", UNSET))


        def _parse_hold_max_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        hold_max_days = _parse_hold_max_days(d.pop("holdMaxDays", UNSET))


        def _parse_hold_remind_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        hold_remind_days = _parse_hold_remind_days(d.pop("holdRemindDays", UNSET))


        sla_keep_owner_when_no_one = d.pop("slaKeepOwnerWhenNoOne", UNSET)

        sla_skip_recalled_owners = d.pop("slaSkipRecalledOwners", UNSET)

        manual_create_self_assign = d.pop("manualCreateSelfAssign", UNSET)

        def _parse_sla_break_start(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sla_break_start = _parse_sla_break_start(d.pop("slaBreakStart", UNSET))


        def _parse_sla_break_end(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sla_break_end = _parse_sla_break_end(d.pop("slaBreakEnd", UNSET))


        def _parse_sla_saturday_end(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sla_saturday_end = _parse_sla_saturday_end(d.pop("slaSaturdayEnd", UNSET))


        def _parse_max_waiting_first_contact(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_waiting_first_contact = _parse_max_waiting_first_contact(d.pop("maxWaitingFirstContact", UNSET))


        block_manual_when_full = d.pop("blockManualWhenFull", UNSET)

        require_reassign_reason = d.pop("requireReassignReason", UNSET)

        sla_handover_to_teams = d.pop("slaHandoverToTeams", UNSET)

        def _parse_sla_leader_remind_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sla_leader_remind_minutes = _parse_sla_leader_remind_minutes(d.pop("slaLeaderRemindMinutes", UNSET))


        def _parse_sla_leader_recall_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sla_leader_recall_minutes = _parse_sla_leader_recall_minutes(d.pop("slaLeaderRecallMinutes", UNSET))


        def _parse_care_warn_working_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        care_warn_working_days = _parse_care_warn_working_days(d.pop("careWarnWorkingDays", UNSET))


        def _parse_care_recall_working_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        care_recall_working_days = _parse_care_recall_working_days(d.pop("careRecallWorkingDays", UNSET))


        def _parse_pause_max_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pause_max_days = _parse_pause_max_days(d.pop("pauseMaxDays", UNSET))


        pause_leader_times = d.pop("pauseLeaderTimes", UNSET)

        def _parse_demo_due_working_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        demo_due_working_days = _parse_demo_due_working_days(d.pop("demoDueWorkingDays", UNSET))


        demo_extend_max_days = d.pop("demoExtendMaxDays", UNSET)

        def _parse_branch_managers(data: object) -> list[BranchManager] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                branch_managers_type_0 = []
                _branch_managers_type_0 = data
                for branch_managers_type_0_item_data in (_branch_managers_type_0):
                    branch_managers_type_0_item = BranchManager.from_dict(branch_managers_type_0_item_data)



                    branch_managers_type_0.append(branch_managers_type_0_item)

                return branch_managers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BranchManager] | None | Unset, data)

        branch_managers = _parse_branch_managers(d.pop("branchManagers", UNSET))


        def _parse_manager_remind_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        manager_remind_minutes = _parse_manager_remind_minutes(d.pop("managerRemindMinutes", UNSET))


        def _parse_manager_auto_assign_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        manager_auto_assign_minutes = _parse_manager_auto_assign_minutes(d.pop("managerAutoAssignMinutes", UNSET))


        sla_require_result = d.pop("slaRequireResult", UNSET)

        owner_from_chat_transfer = d.pop("ownerFromChatTransfer", UNSET)

        def _parse_late_branch_action(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        late_branch_action = _parse_late_branch_action(d.pop("lateBranchAction", UNSET))


        owner_from_gym_contract = d.pop("ownerFromGymContract", UNSET)

        sla_include_no_phone = d.pop("slaIncludeNoPhone", UNSET)

        lead_assignment_settings_dto = cls(
            enabled=enabled,
            assign_on_create=assign_on_create,
            assign_on_import=assign_on_import,
            account_match=account_match,
            presence_aware=presence_aware,
            sla_reassign=sla_reassign,
            notify_on_assign=notify_on_assign,
            team_routing_mode=team_routing_mode,
            default_team_id=default_team_id,
            default_max_leads_per_user=default_max_leads_per_user,
            sla_default_enabled=sla_default_enabled,
            sla_default_remind_minutes=sla_default_remind_minutes,
            sla_default_warn_minutes=sla_default_warn_minutes,
            sla_default_recall_minutes=sla_default_recall_minutes,
            sla_default_escalation_user_ids=sla_default_escalation_user_ids,
            sla_default_interaction_types=sla_default_interaction_types,
            sla_default_business_hours_only=sla_default_business_hours_only,
            sla_default_work_start=sla_default_work_start,
            sla_default_work_end=sla_default_work_end,
            sla_default_work_days=sla_default_work_days,
            notify_on_new_lead=notify_on_new_lead,
            new_lead_notify_user_ids=new_lead_notify_user_ids,
            sla_default_enabled_at=sla_default_enabled_at,
            routing_by_door=routing_by_door,
            chat_via_distribution=chat_via_distribution,
            owner_from_reply_claim=owner_from_reply_claim,
            sla_warn_managers=sla_warn_managers,
            sla_queue_when_exhausted=sla_queue_when_exhausted,
            default_chat_owner_mode=default_chat_owner_mode,
            default_target_user_ids=default_target_user_ids,
            default_target_user_weights=default_target_user_weights,
            hold_max_days=hold_max_days,
            hold_remind_days=hold_remind_days,
            sla_keep_owner_when_no_one=sla_keep_owner_when_no_one,
            sla_skip_recalled_owners=sla_skip_recalled_owners,
            manual_create_self_assign=manual_create_self_assign,
            sla_break_start=sla_break_start,
            sla_break_end=sla_break_end,
            sla_saturday_end=sla_saturday_end,
            max_waiting_first_contact=max_waiting_first_contact,
            block_manual_when_full=block_manual_when_full,
            require_reassign_reason=require_reassign_reason,
            sla_handover_to_teams=sla_handover_to_teams,
            sla_leader_remind_minutes=sla_leader_remind_minutes,
            sla_leader_recall_minutes=sla_leader_recall_minutes,
            care_warn_working_days=care_warn_working_days,
            care_recall_working_days=care_recall_working_days,
            pause_max_days=pause_max_days,
            pause_leader_times=pause_leader_times,
            demo_due_working_days=demo_due_working_days,
            demo_extend_max_days=demo_extend_max_days,
            branch_managers=branch_managers,
            manager_remind_minutes=manager_remind_minutes,
            manager_auto_assign_minutes=manager_auto_assign_minutes,
            sla_require_result=sla_require_result,
            owner_from_chat_transfer=owner_from_chat_transfer,
            late_branch_action=late_branch_action,
            owner_from_gym_contract=owner_from_gym_contract,
            sla_include_no_phone=sla_include_no_phone,
        )

        return lead_assignment_settings_dto

