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
  from ..models.queue_agent_dto import QueueAgentDto
  from ..models.queue_stats_dto import QueueStatsDto





T = TypeVar("T", bound="QueueDetailDto")



@_attrs_define
class QueueDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    type_: None | str | Unset = UNSET
    """ Loại """
    strategy: None | str | Unset = UNSET
    """ Cách chia cuộc gọi """
    max_wait_sec: int | Unset = UNSET
    """ Thời gian chờ tối đa, giây """
    ring_timeout_sec: int | Unset = UNSET
    """ Số giây đổ chuông mỗi nhân viên """
    overflow_action: None | str | Unset = UNSET
    """ Cách xử lý khi quá tải """
    overflow_target_id: None | Unset | UUID = UNSET
    """ Id nơi chuyển khi quá tải """
    overflow_target_name: None | str | Unset = UNSET
    """ Tên nơi chuyển khi quá tải """
    moh_audio_file_id: None | Unset | UUID = UNSET
    """ Id nhạc chờ """
    announce_pos: bool | Unset = UNSET
    """ Báo cho khách vị trí trong hàng chờ """
    announce_wait: bool | Unset = UNSET
    """ Báo cho khách thời gian chờ """
    service_level_threshold_sec: int | Unset = UNSET
    """ Ngưỡng nghe máy đúng hạn, giây """
    service_level_target: float | Unset = UNSET
    """ Mục tiêu phục vụ, % """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    agents: list[QueueAgentDto] | None | Unset = UNSET
    """ Danh sách nhân viên """
    today_stats: QueueStatsDto | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    prefer_last_agent: bool | Unset = UNSET
    """ Ưu tiên nhân viên đã nghe lần trước """
    last_agent_window_minutes: int | Unset = UNSET
    """ Số phút còn ưu tiên nhân viên đã nghe lần trước """





    def to_dict(self) -> dict[str, Any]:
        from ..models.queue_agent_dto import QueueAgentDto # noqa: PLC0415
        from ..models.queue_stats_dto import QueueStatsDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        strategy: None | str | Unset
        if isinstance(self.strategy, Unset):
            strategy = UNSET
        else:
            strategy = self.strategy

        max_wait_sec = self.max_wait_sec

        ring_timeout_sec = self.ring_timeout_sec

        overflow_action: None | str | Unset
        if isinstance(self.overflow_action, Unset):
            overflow_action = UNSET
        else:
            overflow_action = self.overflow_action

        overflow_target_id: None | str | Unset
        if isinstance(self.overflow_target_id, Unset):
            overflow_target_id = UNSET
        elif isinstance(self.overflow_target_id, UUID):
            overflow_target_id = str(self.overflow_target_id)
        else:
            overflow_target_id = self.overflow_target_id

        overflow_target_name: None | str | Unset
        if isinstance(self.overflow_target_name, Unset):
            overflow_target_name = UNSET
        else:
            overflow_target_name = self.overflow_target_name

        moh_audio_file_id: None | str | Unset
        if isinstance(self.moh_audio_file_id, Unset):
            moh_audio_file_id = UNSET
        elif isinstance(self.moh_audio_file_id, UUID):
            moh_audio_file_id = str(self.moh_audio_file_id)
        else:
            moh_audio_file_id = self.moh_audio_file_id

        announce_pos = self.announce_pos

        announce_wait = self.announce_wait

        service_level_threshold_sec = self.service_level_threshold_sec

        service_level_target = self.service_level_target

        is_active = self.is_active

        agents: list[dict[str, Any]] | None | Unset
        if isinstance(self.agents, Unset):
            agents = UNSET
        elif isinstance(self.agents, list):
            agents = []
            for agents_type_0_item_data in self.agents:
                agents_type_0_item = agents_type_0_item_data.to_dict()
                agents.append(agents_type_0_item)


        else:
            agents = self.agents

        today_stats: dict[str, Any] | Unset = UNSET
        if not isinstance(self.today_stats, Unset):
            today_stats = self.today_stats.to_dict()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        prefer_last_agent = self.prefer_last_agent

        last_agent_window_minutes = self.last_agent_window_minutes


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if strategy is not UNSET:
            field_dict["strategy"] = strategy
        if max_wait_sec is not UNSET:
            field_dict["maxWaitSec"] = max_wait_sec
        if ring_timeout_sec is not UNSET:
            field_dict["ringTimeoutSec"] = ring_timeout_sec
        if overflow_action is not UNSET:
            field_dict["overflowAction"] = overflow_action
        if overflow_target_id is not UNSET:
            field_dict["overflowTargetId"] = overflow_target_id
        if overflow_target_name is not UNSET:
            field_dict["overflowTargetName"] = overflow_target_name
        if moh_audio_file_id is not UNSET:
            field_dict["mohAudioFileId"] = moh_audio_file_id
        if announce_pos is not UNSET:
            field_dict["announcePos"] = announce_pos
        if announce_wait is not UNSET:
            field_dict["announceWait"] = announce_wait
        if service_level_threshold_sec is not UNSET:
            field_dict["serviceLevelThresholdSec"] = service_level_threshold_sec
        if service_level_target is not UNSET:
            field_dict["serviceLevelTarget"] = service_level_target
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if agents is not UNSET:
            field_dict["agents"] = agents
        if today_stats is not UNSET:
            field_dict["todayStats"] = today_stats
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if prefer_last_agent is not UNSET:
            field_dict["preferLastAgent"] = prefer_last_agent
        if last_agent_window_minutes is not UNSET:
            field_dict["lastAgentWindowMinutes"] = last_agent_window_minutes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.queue_agent_dto import QueueAgentDto # noqa: PLC0415
        from ..models.queue_stats_dto import QueueStatsDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))


        def _parse_strategy(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        strategy = _parse_strategy(d.pop("strategy", UNSET))


        max_wait_sec = d.pop("maxWaitSec", UNSET)

        ring_timeout_sec = d.pop("ringTimeoutSec", UNSET)

        def _parse_overflow_action(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        overflow_action = _parse_overflow_action(d.pop("overflowAction", UNSET))


        def _parse_overflow_target_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                overflow_target_id_type_0 = UUID(data)



                return overflow_target_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        overflow_target_id = _parse_overflow_target_id(d.pop("overflowTargetId", UNSET))


        def _parse_overflow_target_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        overflow_target_name = _parse_overflow_target_name(d.pop("overflowTargetName", UNSET))


        def _parse_moh_audio_file_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                moh_audio_file_id_type_0 = UUID(data)



                return moh_audio_file_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        moh_audio_file_id = _parse_moh_audio_file_id(d.pop("mohAudioFileId", UNSET))


        announce_pos = d.pop("announcePos", UNSET)

        announce_wait = d.pop("announceWait", UNSET)

        service_level_threshold_sec = d.pop("serviceLevelThresholdSec", UNSET)

        service_level_target = d.pop("serviceLevelTarget", UNSET)

        is_active = d.pop("isActive", UNSET)

        def _parse_agents(data: object) -> list[QueueAgentDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                agents_type_0 = []
                _agents_type_0 = data
                for agents_type_0_item_data in (_agents_type_0):
                    agents_type_0_item = QueueAgentDto.from_dict(agents_type_0_item_data)



                    agents_type_0.append(agents_type_0_item)

                return agents_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QueueAgentDto] | None | Unset, data)

        agents = _parse_agents(d.pop("agents", UNSET))


        _today_stats = d.pop("todayStats", UNSET)
        today_stats: QueueStatsDto | Unset
        if isinstance(_today_stats,  Unset):
            today_stats = UNSET
        else:
            today_stats = QueueStatsDto.from_dict(_today_stats)




        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        prefer_last_agent = d.pop("preferLastAgent", UNSET)

        last_agent_window_minutes = d.pop("lastAgentWindowMinutes", UNSET)

        queue_detail_dto = cls(
            id=id,
            name=name,
            type_=type_,
            strategy=strategy,
            max_wait_sec=max_wait_sec,
            ring_timeout_sec=ring_timeout_sec,
            overflow_action=overflow_action,
            overflow_target_id=overflow_target_id,
            overflow_target_name=overflow_target_name,
            moh_audio_file_id=moh_audio_file_id,
            announce_pos=announce_pos,
            announce_wait=announce_wait,
            service_level_threshold_sec=service_level_threshold_sec,
            service_level_target=service_level_target,
            is_active=is_active,
            agents=agents,
            today_stats=today_stats,
            created_at=created_at,
            prefer_last_agent=prefer_last_agent,
            last_agent_window_minutes=last_agent_window_minutes,
        )

        return queue_detail_dto

