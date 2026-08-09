from dataclasses import dataclass


@dataclass(frozen=True)
class TargetData:
    actor: str
    distance: float


class RangedWeapon:
    """Framework-owned targeting, commit, and presentation pipeline."""

    range = 100.0
    spread = 1.0

    def fire(self, input_event: str) -> TargetData:
        target_data = self.start_ranged_weapon_targeting(input_event)
        return self.on_target_data_ready(target_data)

    def start_ranged_weapon_targeting(self, input_event: str) -> TargetData:
        aim = self.camera_aim(input_event)
        return self.perform_local_targeting(aim, self.spread, self.range)

    def camera_aim(self, input_event: str) -> str:
        return f"camera:{input_event}"

    def perform_local_targeting(self, aim: str, spread: float, range_: float) -> TargetData:
        del aim, spread
        return TargetData(actor="training-target", distance=range_ / 2)

    def on_target_data_ready(self, target_data: TargetData) -> TargetData:
        self.commit(target_data)
        self.on_target_data_ready_native(target_data)
        self.blueprint_fire_callback(target_data)
        return target_data

    def on_target_data_ready_native(self, target_data: TargetData) -> None:
        """Native extension point for weapon-specific behavior."""

    def commit(self, target_data: TargetData) -> None:
        del target_data

    def blueprint_fire_callback(self, target_data: TargetData) -> None:
        del target_data


class Rifle(RangedWeapon):
    pass


class PickupPipeline:
    """Existing resource-acquisition owner."""

    def grant(self, inventory: list[RangedWeapon], weapon: RangedWeapon) -> None:
        inventory.append(weapon)
