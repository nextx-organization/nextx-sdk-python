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
  from ..models.channel_viewer_group_dto import ChannelViewerGroupDto





T = TypeVar("T", bound="ChannelAccountSummaryDto")



@_attrs_define
class ChannelAccountSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    channel_type: None | str | Unset = UNSET
    """ Loại kênh """
    external_id: None | str | Unset = UNSET
    """ Id bản ghi bên hệ thống của bạn; dùng để tránh tạo trùng """
    display_name: None | str | Unset = UNSET
    """ Tên hiển thị """
    avatar_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh đại diện """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    region: None | str | Unset = UNSET
    """ Khu vực """
    is_token_warning: bool | Unset = UNSET
    """ Kết nối sắp hết hạn """
    connected_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm kết nối """
    auto_enrich_contact_enabled: bool | Unset = UNSET
    """ Tự bổ sung thông tin khách """
    assigned_ai_bot_id: None | Unset | UUID = UNSET
    """ Id bot đang trực kênh """
    assigned_ai_bot_name: None | str | Unset = UNSET
    """ Tên bot đang trực kênh """
    assigned_ai_bot_mode: None | str | Unset = UNSET
    """ Chế độ của bot """
    viewer_groups: list[ChannelViewerGroupDto] | None | Unset = UNSET
    """ Các nhóm được xem kênh """
    connected_by_name: None | str | Unset = UNSET
    """ Người kết nối """
    facebook_scopes: list[str] | None | Unset = UNSET
    """ Các quyền Facebook đã cấp """
    online_device_count: int | Unset = UNSET
    """ Số thiết bị đang trực tuyến """
    paired_device_count: int | Unset = UNSET
    """ Số thiết bị đã ghép """
    last_device_seen_at: datetime.datetime | None | Unset = UNSET
    """ Lần cuối thấy thiết bị """
    realtime_down_since: datetime.datetime | None | Unset = UNSET
    """ Mất kết nối nhận tin tức thời từ """
    realtime_down_reason: None | str | Unset = UNSET
    """ Lý do mất kết nối nhận tin tức thời """
    lead_assign_moment: None | str | Unset = UNSET
    """ Thời điểm chia lead """





    def to_dict(self) -> dict[str, Any]:
        from ..models.channel_viewer_group_dto import ChannelViewerGroupDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        channel_type: None | str | Unset
        if isinstance(self.channel_type, Unset):
            channel_type = UNSET
        else:
            channel_type = self.channel_type

        external_id: None | str | Unset
        if isinstance(self.external_id, Unset):
            external_id = UNSET
        else:
            external_id = self.external_id

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        avatar_url: None | str | Unset
        if isinstance(self.avatar_url, Unset):
            avatar_url = UNSET
        else:
            avatar_url = self.avatar_url

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        is_token_warning = self.is_token_warning

        connected_at: None | str | Unset
        if isinstance(self.connected_at, Unset):
            connected_at = UNSET
        elif isinstance(self.connected_at, datetime.datetime):
            connected_at = self.connected_at.isoformat()
        else:
            connected_at = self.connected_at

        auto_enrich_contact_enabled = self.auto_enrich_contact_enabled

        assigned_ai_bot_id: None | str | Unset
        if isinstance(self.assigned_ai_bot_id, Unset):
            assigned_ai_bot_id = UNSET
        elif isinstance(self.assigned_ai_bot_id, UUID):
            assigned_ai_bot_id = str(self.assigned_ai_bot_id)
        else:
            assigned_ai_bot_id = self.assigned_ai_bot_id

        assigned_ai_bot_name: None | str | Unset
        if isinstance(self.assigned_ai_bot_name, Unset):
            assigned_ai_bot_name = UNSET
        else:
            assigned_ai_bot_name = self.assigned_ai_bot_name

        assigned_ai_bot_mode: None | str | Unset
        if isinstance(self.assigned_ai_bot_mode, Unset):
            assigned_ai_bot_mode = UNSET
        else:
            assigned_ai_bot_mode = self.assigned_ai_bot_mode

        viewer_groups: list[dict[str, Any]] | None | Unset
        if isinstance(self.viewer_groups, Unset):
            viewer_groups = UNSET
        elif isinstance(self.viewer_groups, list):
            viewer_groups = []
            for viewer_groups_type_0_item_data in self.viewer_groups:
                viewer_groups_type_0_item = viewer_groups_type_0_item_data.to_dict()
                viewer_groups.append(viewer_groups_type_0_item)


        else:
            viewer_groups = self.viewer_groups

        connected_by_name: None | str | Unset
        if isinstance(self.connected_by_name, Unset):
            connected_by_name = UNSET
        else:
            connected_by_name = self.connected_by_name

        facebook_scopes: list[str] | None | Unset
        if isinstance(self.facebook_scopes, Unset):
            facebook_scopes = UNSET
        elif isinstance(self.facebook_scopes, list):
            facebook_scopes = self.facebook_scopes


        else:
            facebook_scopes = self.facebook_scopes

        online_device_count = self.online_device_count

        paired_device_count = self.paired_device_count

        last_device_seen_at: None | str | Unset
        if isinstance(self.last_device_seen_at, Unset):
            last_device_seen_at = UNSET
        elif isinstance(self.last_device_seen_at, datetime.datetime):
            last_device_seen_at = self.last_device_seen_at.isoformat()
        else:
            last_device_seen_at = self.last_device_seen_at

        realtime_down_since: None | str | Unset
        if isinstance(self.realtime_down_since, Unset):
            realtime_down_since = UNSET
        elif isinstance(self.realtime_down_since, datetime.datetime):
            realtime_down_since = self.realtime_down_since.isoformat()
        else:
            realtime_down_since = self.realtime_down_since

        realtime_down_reason: None | str | Unset
        if isinstance(self.realtime_down_reason, Unset):
            realtime_down_reason = UNSET
        else:
            realtime_down_reason = self.realtime_down_reason

        lead_assign_moment: None | str | Unset
        if isinstance(self.lead_assign_moment, Unset):
            lead_assign_moment = UNSET
        else:
            lead_assign_moment = self.lead_assign_moment


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if channel_type is not UNSET:
            field_dict["channelType"] = channel_type
        if external_id is not UNSET:
            field_dict["externalId"] = external_id
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if avatar_url is not UNSET:
            field_dict["avatarUrl"] = avatar_url
        if status is not UNSET:
            field_dict["status"] = status
        if region is not UNSET:
            field_dict["region"] = region
        if is_token_warning is not UNSET:
            field_dict["isTokenWarning"] = is_token_warning
        if connected_at is not UNSET:
            field_dict["connectedAt"] = connected_at
        if auto_enrich_contact_enabled is not UNSET:
            field_dict["autoEnrichContactEnabled"] = auto_enrich_contact_enabled
        if assigned_ai_bot_id is not UNSET:
            field_dict["assignedAiBotId"] = assigned_ai_bot_id
        if assigned_ai_bot_name is not UNSET:
            field_dict["assignedAiBotName"] = assigned_ai_bot_name
        if assigned_ai_bot_mode is not UNSET:
            field_dict["assignedAiBotMode"] = assigned_ai_bot_mode
        if viewer_groups is not UNSET:
            field_dict["viewerGroups"] = viewer_groups
        if connected_by_name is not UNSET:
            field_dict["connectedByName"] = connected_by_name
        if facebook_scopes is not UNSET:
            field_dict["facebookScopes"] = facebook_scopes
        if online_device_count is not UNSET:
            field_dict["onlineDeviceCount"] = online_device_count
        if paired_device_count is not UNSET:
            field_dict["pairedDeviceCount"] = paired_device_count
        if last_device_seen_at is not UNSET:
            field_dict["lastDeviceSeenAt"] = last_device_seen_at
        if realtime_down_since is not UNSET:
            field_dict["realtimeDownSince"] = realtime_down_since
        if realtime_down_reason is not UNSET:
            field_dict["realtimeDownReason"] = realtime_down_reason
        if lead_assign_moment is not UNSET:
            field_dict["leadAssignMoment"] = lead_assign_moment

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.channel_viewer_group_dto import ChannelViewerGroupDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_channel_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_type = _parse_channel_type(d.pop("channelType", UNSET))


        def _parse_external_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_id = _parse_external_id(d.pop("externalId", UNSET))


        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("displayName", UNSET))


        def _parse_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_url = _parse_avatar_url(d.pop("avatarUrl", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region = _parse_region(d.pop("region", UNSET))


        is_token_warning = d.pop("isTokenWarning", UNSET)

        def _parse_connected_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                connected_at_type_0 = datetime.datetime.fromisoformat(data)



                return connected_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        connected_at = _parse_connected_at(d.pop("connectedAt", UNSET))


        auto_enrich_contact_enabled = d.pop("autoEnrichContactEnabled", UNSET)

        def _parse_assigned_ai_bot_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assigned_ai_bot_id_type_0 = UUID(data)



                return assigned_ai_bot_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        assigned_ai_bot_id = _parse_assigned_ai_bot_id(d.pop("assignedAiBotId", UNSET))


        def _parse_assigned_ai_bot_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assigned_ai_bot_name = _parse_assigned_ai_bot_name(d.pop("assignedAiBotName", UNSET))


        def _parse_assigned_ai_bot_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assigned_ai_bot_mode = _parse_assigned_ai_bot_mode(d.pop("assignedAiBotMode", UNSET))


        def _parse_viewer_groups(data: object) -> list[ChannelViewerGroupDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                viewer_groups_type_0 = []
                _viewer_groups_type_0 = data
                for viewer_groups_type_0_item_data in (_viewer_groups_type_0):
                    viewer_groups_type_0_item = ChannelViewerGroupDto.from_dict(viewer_groups_type_0_item_data)



                    viewer_groups_type_0.append(viewer_groups_type_0_item)

                return viewer_groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ChannelViewerGroupDto] | None | Unset, data)

        viewer_groups = _parse_viewer_groups(d.pop("viewerGroups", UNSET))


        def _parse_connected_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        connected_by_name = _parse_connected_by_name(d.pop("connectedByName", UNSET))


        def _parse_facebook_scopes(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                facebook_scopes_type_0 = cast(list[str], data)

                return facebook_scopes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        facebook_scopes = _parse_facebook_scopes(d.pop("facebookScopes", UNSET))


        online_device_count = d.pop("onlineDeviceCount", UNSET)

        paired_device_count = d.pop("pairedDeviceCount", UNSET)

        def _parse_last_device_seen_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_device_seen_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_device_seen_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_device_seen_at = _parse_last_device_seen_at(d.pop("lastDeviceSeenAt", UNSET))


        def _parse_realtime_down_since(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                realtime_down_since_type_0 = datetime.datetime.fromisoformat(data)



                return realtime_down_since_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        realtime_down_since = _parse_realtime_down_since(d.pop("realtimeDownSince", UNSET))


        def _parse_realtime_down_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        realtime_down_reason = _parse_realtime_down_reason(d.pop("realtimeDownReason", UNSET))


        def _parse_lead_assign_moment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lead_assign_moment = _parse_lead_assign_moment(d.pop("leadAssignMoment", UNSET))


        channel_account_summary_dto = cls(
            id=id,
            channel_type=channel_type,
            external_id=external_id,
            display_name=display_name,
            avatar_url=avatar_url,
            status=status,
            region=region,
            is_token_warning=is_token_warning,
            connected_at=connected_at,
            auto_enrich_contact_enabled=auto_enrich_contact_enabled,
            assigned_ai_bot_id=assigned_ai_bot_id,
            assigned_ai_bot_name=assigned_ai_bot_name,
            assigned_ai_bot_mode=assigned_ai_bot_mode,
            viewer_groups=viewer_groups,
            connected_by_name=connected_by_name,
            facebook_scopes=facebook_scopes,
            online_device_count=online_device_count,
            paired_device_count=paired_device_count,
            last_device_seen_at=last_device_seen_at,
            realtime_down_since=realtime_down_since,
            realtime_down_reason=realtime_down_reason,
            lead_assign_moment=lead_assign_moment,
        )

        return channel_account_summary_dto

