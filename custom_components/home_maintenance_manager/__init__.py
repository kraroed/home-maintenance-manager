from .backup import (
    async_setup_automatic_backup,
    async_setup_backup_services,
    async_unload_backup_services,
)
from .completion_service import (
    async_setup_completion_service,
    async_unload_completion_service,
)
from .const import CONF_ENABLED_TASK_IDS, DOMAIN, PLATFORMS
from .coordinator import MaintenanceCoordinator
from .history_export import async_setup_history_export, async_unload_history_export
from .notifications import async_setup_notifications
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.event import async_track_time_change

from .task_manager import TaskManager
from .update_backups import async_setup_update_backups


CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)


async def async_setup(hass, config):
    return True


async def async_setup_entry(hass, entry):
    await async_setup_history_export(hass)
    enabled_task_ids = entry.options.get(
        CONF_ENABLED_TASK_IDS,
        entry.data.get(CONF_ENABLED_TASK_IDS, []),
    )
    task_intervals = entry.options.get("task_intervals", {})
    custom_tasks = entry.options.get("custom_tasks", [])
    equipment_records = entry.options.get("equipment_records", [])
    manager = TaskManager(
        hass,
        entry.entry_id,
        enabled_task_ids,
        task_intervals,
        custom_tasks,
        equipment_records,
        entry.options.get("season_windows"),
        entry.options.get("task_area_assignments", {}),
    )
    manager.property_name = entry.data.get("property_name", entry.title)
    await manager.async_load()
    await manager.async_record_backlog_snapshot()

    coordinator = MaintenanceCoordinator(hass, manager)
    await coordinator.async_config_entry_first_refresh()

    async def record_daily_backlog(now):
        await manager.async_record_backlog_snapshot()
        await coordinator.async_request_refresh()

    cancel_backlog_snapshots = async_track_time_change(
        hass, record_daily_backlog, hour=0, minute=5, second=0
    )

    cancel_notifications = await async_setup_notifications(
        hass, entry, manager, coordinator
    )

    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = {
        "manager": manager,
        "coordinator": coordinator,
        "cancel_notifications": cancel_notifications,
        "property_name": entry.data.get("property_name", entry.title),
        "config_entry": entry,
    }
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    await async_setup_completion_service(hass)
    await async_setup_backup_services(hass)
    cancel_automatic_backup = async_setup_automatic_backup(
        hass, entry, hass.data[DOMAIN][entry.entry_id]
    )
    cancel_update_backup_listener = async_setup_update_backups(
        hass, entry, hass.data[DOMAIN][entry.entry_id]
    )

    entry.async_on_unload(entry.add_update_listener(async_reload_entry))
    entry.async_on_unload(cancel_notifications)
    entry.async_on_unload(cancel_backlog_snapshots)
    entry.async_on_unload(cancel_automatic_backup)
    entry.async_on_unload(cancel_update_backup_listener)
    return True


async def async_reload_entry(hass, entry):
    await hass.config_entries.async_reload(entry.entry_id)


async def async_unload_entry(hass, entry):
    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unload_ok:
        hass.data[DOMAIN].pop(entry.entry_id, None)
        if not hass.data[DOMAIN]:
            await async_unload_history_export(hass)
            await async_unload_completion_service(hass)
            await async_unload_backup_services(hass)
    return unload_ok
