# Breaker day run 2026-12-07

Game data: 1556 flagged lines (PoB 0.23.1, patch 0_5)

## Patch changes applied (a number change to a gem shows here and in the condition scan's dps, not in the wording)
```
Supercritical: base_critical_strike_multiplier_+=75
Charge Regulation: charge_mastery_skill_speed_+%_with_frenzy_charges x0.750..x0.760 (levels 14-20)
Comet: - total_cast_time_+_ms
Comet: + base_spell_cast_time_ms 1400
Comet: - total_cast_time_+_ms
Comet: + base_spell_cast_time_ms 1400
Skyfall: - total_cast_time_+_ms
Skyfall: + base_spell_cast_time_ms 1400
Skyfall: - total_cast_time_+_ms
Skyfall: + base_spell_cast_time_ms 1400
Earthquake: attackSpeedMultiplier=0 at every level
Earthquake: - jagged_ground_effect_+%
Earthquake: + additional_weapon_base_attack_time_ms 200
Earthquake: - jagged_ground_effect_+%
Earthquake: + additional_weapon_base_attack_time_ms 200
Ice Shot: base_number_of_projectiles=7 at every level
Ice Shot: + number_of_projectiles_cannot_be_modified 1
Wind Serpent's Fury: baseMultiplier x2.000..x2.000 (levels 13-20)
Lightning Spear: movement_speed_+%_final_while_performing_action=-50
Lightning Spear: movement_speed_+%_final_while_performing_action=-50
Twister: movement_speed_+%_final_while_performing_action=-50
Glacial Lance: movement_speed_+%_final_while_performing_action=-50
Glacial Lance: movement_speed_+%_final_while_performing_action=-50
Explosive Spear: movement_speed_+%_final_while_performing_action=-50
Explosive Spear: movement_speed_+%_final_while_performing_action=-50
Explosive Spear: movement_speed_+%_final_while_performing_action=-50
Whirlwind Lance: movement_speed_+%_final_while_performing_action=-50
Whirlwind Lance: movement_speed_+%_final_while_performing_action=-50
Storm Lance: movement_speed_+%_final_while_performing_action=-50
Storm Lance: movement_speed_+%_final_while_performing_action=-50
Storm Lance: movement_speed_+%_final_while_performing_action=-50
Storm Lance: movement_speed_+%_final_while_performing_action=-50
Fireball: spell_maximum_base_fire_damage x1.091..x1.188 (levels 3-20)
Fireball: spell_maximum_base_fire_damage x1.091..x1.188 (levels 3-20)
Fireball: spell_maximum_base_fire_damage x1.091..x1.188 (levels 3-20)
Fireball: spell_minimum_base_fire_damage x1.067..x1.188 (levels 3-20)
Fireball: spell_minimum_base_fire_damage x1.067..x1.188 (levels 3-20)
Fireball: spell_minimum_base_fire_damage x1.067..x1.188 (levels 3-20)
Flame Breath: cooldown=6 at every level
Flame Breath: movement_speed_+%_final_while_performing_action=-30
Glacial Lance: baseMultiplier x1.023..x1.127 (levels 7-20)
Flameblast: cooldown=0 at every level
Eye of Winter: cooldown=0 at every level
Snap: cooldown=0 at every level
Lightning Conduit: cooldown=0 at every level
Twister: baseMultiplier x0.812..x0.737 (levels 1-20)
Twister: twister_hit_interval_ms=1000
Escape Shot: - total_attack_time_+_ms
Escape Shot: + additional_weapon_base_attack_time_ms 400
EscapeShotIceFragmentPlayer: baseMultiplier x1.000..x1.310 (levels 1-20)
Gas Arrow: baseMultiplier x2.088..x3.117 (levels 7-20)
Gas Arrow: baseMultiplier x2.374..x3.573 (levels 7-20)
Lightning Arrow: attackSpeedMultiplier=0 at every level
Poisonburst Arrow: base_skill_effect_duration=4000
Snipe: snipe_damage_+%_final_if_created_from_unique=0 at every level
Snipe: baseMultiplier x0.634..x0.762 (levels 3-20)
Spiral Volley: spiral_volley_damage_+%_final_per_frenzy_charge_consumed=60
Spiral Volley: spiral_volley_X_chains_per_frenzy_charge_consumed=2
Spiral Volley: - total_attack_time_+_ms
Spiral Volley: + additional_weapon_base_attack_time_ms 400
Stormcaller Arrow: attackSpeedMultiplier=-10 at every level
Stormcaller Arrow: baseMultiplier x1.009..x1.306 (levels 3-20)
Toxic Domain: toxic_domain_healing_per_minute_+ x2.000..x2.000 (levels 13-20)
Toxic Domain: toxic_domain_healing_per_minute_+ x2.000..x2.000 (levels 13-20)
Toxic Domain: baseMultiplier x1.060..x1.160 (levels 13-20)
Toxic Growth: base_number_of_projectiles=4
Toxic Growth: number_of_poisonbloom_arrow_bloom_allowed=12
Toxic Growth: number_of_poisonbloom_arrow_bloom_allowed=12
Vine Arrow: base_skill_effect_duration=12000
Vine Arrow: base_skill_effect_duration=12000
ArtilleryBallistaProjectilePlayer: baseMultiplier x1.208..x1.300 (levels 7-20)
Cluster Grenade: consume_X_heat_on_skill_use=5
Cluster Grenade: consume_X_heat_on_skill_use=5
Fragmentation Rounds: - frag_rounds_damage_+%_final_if_created_from_unique
Explosive Grenade: consume_X_heat_on_skill_use=5
Gas Grenade: active_skill_base_area_of_effect_radius=18 at every level
Gas Grenade: baseMultiplier x1.197..x1.201 (levels 5-20)
Gas Grenade: baseMultiplier x1.064..x1.273 (levels 5-20)
Incendiary Shot: consume_X_heat_on_skill_use=5
Incendiary Shot: baseMultiplier x1.083..x1.111 (levels 3-20)
Mortar Cannon: base_totem_duration=12000
Plasma Blast: - total_attack_time_+_ms
Plasma Blast: + additional_weapon_base_attack_time_ms 2000
SiegeBallistaProjectilePlayer: baseMultiplier x1.227..x1.318 (levels 9-20)
SiegeBallistaProjectilePlayer: baseMultiplier x1.227..x1.318 (levels 9-20)
Siege Ballista: base_totem_duration=12000
Shockburst Rounds: baseMultiplier x3.000..x5.278 (levels 1-20)
Stormblast Bolts: baseMultiplier x1.203..x1.345 (levels 9-20)
Arc: arc_damage_+%_final_from_infusion_consumption=100
Arc: spell_maximum_base_lightning_damage x1.513..x1.516 (levels 5-20)
Arc: spell_minimum_base_lightning_damage x1.500..x1.550 (levels 5-20)
Ball Lightning: active_skill_shock_chance_+%_final=500
Ball Lightning: spell_maximum_base_lightning_damage x1.061..x1.133 (levels 11-20)
Ball Lightning: spell_minimum_base_lightning_damage x1.000..x1.000 (levels 11-20)
Elemental Weakness: base_skill_effect_duration x1.312..x1.216 (levels 7-20)
Temporal Chains: base_skill_effect_duration x1.312..x1.216 (levels 7-20)
Vulnerability: base_skill_effect_duration x1.312..x1.216 (levels 7-20)
Eye of Winter: eye_of_winter_damage_%_to_gain_as_element_per_ground_effect_type=50
Eye of Winter: eye_of_winter_first_hit_damage_+%_final=400
Eye of Winter: base_number_of_projectiles=20
Eye of Winter: + base_spell_cast_time_ms 600
Eye of Winter: spell_maximum_base_cold_damage x0.542..x0.542 (levels 13-20)
Eye of Winter: spell_minimum_base_cold_damage x0.562..x0.550 (levels 13-20)
Firestorm: spell_maximum_base_cold_damage x1.200..x1.196 (levels 11-20)
Firestorm: spell_maximum_base_lightning_damage x1.188..x1.195 (levels 11-20)
Firestorm: spell_minimum_base_fire_damage x1.194..x1.198 (levels 11-20)
Firestorm: spell_minimum_base_cold_damage x1.185..x1.200 (levels 11-20)
Firestorm: spell_maximum_base_fire_damage x1.191..x1.198 (levels 11-20)
Firestorm: spell_minimum_base_lightning_damage x1.250..x1.188 (levels 11-20)
Frost Wall: storedUses=1 at every level
Frost Wall: cooldown=3 at every level
Incinerate: movement_speed_+%_final_while_performing_action=-50
Incinerate: movement_speed_+%_final_while_performing_action=-50
Incinerate: base_fire_damage_to_deal_per_minute x3.498..x3.500 (levels 9-20)
Lightning Conduit: - total_cast_time_+_ms
Lightning Conduit: + base_spell_cast_time_ms 1400
Lightning Conduit: spell_maximum_base_lightning_damage x0.702..x0.701 (levels 13-20)
Lightning Conduit: spell_minimum_base_lightning_damage x0.710..x0.704 (levels 13-20)
Lightning Warp: base_skill_effect_duration=6000
Snap: + base_spell_cast_time_ms 250
Snap: + base_spell_cast_time_ms 250
Snap: + base_spell_cast_time_ms 250
Snap: - snap_damage_+%_final_if_created_from_unique
Spark: spark_min_time_between_target_clearing_ms=1000
Spark: spark_min_time_between_target_clearing_ms=1000
Armour Breaker: attackSpeedMultiplier=0 at every level
Armour Breaker: active_skill_attack_speed_+%_final_while_dual_wielding=30
Armour Breaker: - melee_range_+
Armour Breaker: + additional_weapon_base_attack_time_ms 150
Boneshatter: attackSpeedMultiplier=0 at every level
Boneshatter: + additional_weapon_base_attack_time_ms 450
Boneshatter: + additional_weapon_base_attack_time_ms 450
Boneshatter: - melee_range_+
Earthshatter: attackSpeedMultiplier=0 at every level
Earthshatter: base_skill_effect_duration=8000
Earthshatter: + additional_weapon_base_attack_time_ms 100
Earthshatter: base_skill_effect_duration=8000
Earthshatter: + additional_weapon_base_attack_time_ms 100
Forge Hammer: attackSpeedMultiplier=0 at every level
Forge Hammer: + additional_weapon_base_attack_time_ms 300
Forge Hammer: + additional_weapon_base_attack_time_ms 300
Leap Slam: - total_attack_time_+_ms
Leap Slam: + additional_weapon_base_attack_time_ms 650
Molten Blast: attackSpeedMultiplier=0 at every level
Molten Blast: + additional_weapon_base_attack_time_ms 200
Molten Blast: + additional_weapon_base_attack_time_ms 200
Shield Wall: attackTime=1000 at every level
Sunder: attackSpeedMultiplier=0 at every level
Sunder: + additional_weapon_base_attack_time_ms 700
Sunder: + additional_weapon_base_attack_time_ms 700
Volcanic Fissure: attackSpeedMultiplier=0 at every level
Volcanic Fissure: + additional_weapon_base_attack_time_ms 150
Essence Drain: base_chaos_damage_to_deal_per_minute x0.855..x1.026 (levels 3-20)
Essence Drain: base_chaos_damage_to_deal_per_minute x1.000..x1.181 (levels 20-30)
Enfeeble: base_skill_effect_duration x1.290..x1.216 (levels 3-20)
ShatteringRoarSkeletalBruteMinion: cooldown=3 at every level
IceArmourSkeletonMageMinion: cooldown=6 at every level
IceArmourSkeletonMageMinion: base_skill_effect_duration=4000
GasShotSkeletonSniperMinion: cooldown=4 at every level
Ferocious Roar: warcry_grant_break_X_armour_on_hit x0.7
Pounce: - total_attack_time_+_ms
Pounce: + additional_weapon_base_attack_time_ms 350
Rampage: baseMultiplier x1.06
Rolling Magma: attackSpeedMultiplier=0 at every level
Rolling Magma: movement_speed_+%_final_while_performing_action=-50
Spell Totem: spell_totem_damage_+%_final_per_power_charge_consumed=20
Tornado: base_physical_damage_to_deal_per_minute x1.5
Volcano: spell_maximum_base_fire_damage x1.000..x1.072 (levels 1-20)
Volcano: spell_minimum_base_fire_damage x0.500..x1.066 (levels 1-20)
Volcano: spell_maximum_base_fire_damage x1.000..x1.080 (levels 1-20)
Volcano: spell_minimum_base_fire_damage x1.000..x1.076 (levels 1-20)
Wing Blast: - total_attack_time_+_ms
Wing Blast: + additional_weapon_base_attack_time_ms 300
Wing Blast: baseMultiplier x1.1
Blood Hunt: - total_attack_time_+_ms
Blood Hunt: + additional_weapon_base_attack_time_ms 150
Disengage: - total_attack_time_+_ms
Disengage: + additional_weapon_base_attack_time_ms 200
Elemental Sundering: attackSpeedMultiplier=-20 at every level
Elemental Sundering: - elemental_sundering_damage_+%_final_if_created_from_unique
Explosive Spear: base_ignite_effect_+% -> active_skill_ignite_effect_+%_final
Explosive Spear: baseMultiplier x1.000..x1.128 (levels 1-20)
Rake: - total_attack_time_+_ms
Rake: - active_skill_bleeding_effect_+%_final
Rake: + additional_weapon_base_attack_time_ms 400
Spear of Solaris: - total_attack_time_+_ms
Spear of Solaris: + additional_weapon_base_attack_time_ms 1400
Spear of Solaris: baseMultiplier x1.119..x1.109 (levels 13-20)
Storm Lance: baseMultiplier x1.000..x1.121 (levels 5-20)
Storm Lance: baseMultiplier x1.022..x1.311 (levels 5-20)
Thunderous Leap: - total_attack_time_+_ms
Thunderous Leap: + additional_weapon_base_attack_time_ms 1100
Glacial Cascade: attackSpeedMultiplier=-20 at every level
Hand of Chayula: attackSpeedMultiplier=0 at every level
Hand of Chayula: - total_attack_time_+_ms
Hand of Chayula: + additional_weapon_base_attack_time_ms 500
Gathering Storm: - total_attack_time_+_ms
Gathering Storm: + additional_weapon_base_attack_time_ms 800
Gathering Storm: - total_attack_time_+_ms
Gathering Storm: + additional_weapon_base_attack_time_ms 800
Gathering Storm: - total_attack_time_+_ms
Gathering Storm: + additional_weapon_base_attack_time_ms 800
Gathering Storm: - total_attack_time_+_ms
Gathering Storm: + additional_weapon_base_attack_time_ms 800
Tempest Flurry: baseMultiplier x1.15 (Third Strike)
Tempest Flurry: baseMultiplier x1.15 (Fourth Strike)
Vaulting Impact: - total_attack_time_+_ms
Vaulting Impact: + additional_weapon_base_attack_time_ms 1000
Vaulting Impact: - total_attack_time_+_ms
Vaulting Impact: + additional_weapon_base_attack_time_ms 1000
Vaulting Impact: exploit_debuff_attack_damage_to_convert_to_magnitude_%=20
Wave of Frost: baseMultiplier x1.12
Whirling Assault: area_of_effect_+%_final_from_whirling_assault_level=0 at every level
Whirling Assault: - total_attack_time_+_ms
Whirling Assault: + additional_weapon_base_attack_time_ms 1500
Wind Blast: baseMultiplier x1.1
Grim Pillars: spell_maximum_base_cold_damage x0.745..x0.745 (levels 20-20)
Grim Pillars: spell_minimum_base_cold_damage x0.747..x0.747 (levels 20-20)
Grim Pillars: spell_maximum_base_cold_damage x0.799..x0.799 (levels 20-20)
Grim Pillars: spell_minimum_base_cold_damage x0.805..x0.805 (levels 20-20)
Grim Pillars: grim_pillars_number_of_pillars_to_create=5
Grim Pillars: + base_spell_cast_time_ms 300
Grim Pillars: grim_pillars_number_of_pillars_to_create=5
Grim Pillars: + base_spell_cast_time_ms 300
Repulsion: base_skill_effect_duration x1.290..x1.216 (levels 3-20)
DefianceBannerPlayer: base_skill_effect_duration=10000 at every level
DefianceBannerPlayer: active_skill_requires_X_glory=100
DefianceBannerPlayer: active_skill_generates_mp_%_glory_per_attack_hit=50
DreadBannerPlayer: base_skill_effect_duration=10000 at every level
DreadBannerPlayer: active_skill_requires_X_glory=100
DreadBannerPlayer: active_skill_generates_mp_%_glory_per_attack_hit=50
WarBannerPlayer: base_skill_effect_duration=10000 at every level
WarBannerPlayer: active_skill_requires_X_glory=100
WarBannerPlayer: active_skill_generates_mp_%_glory_per_attack_hit=50
Alchemist's Boon: skill_alchemists_boon_generate_x_charges_for_any_flask_per_minute x2.400..x2.871 (levels 4-20)
Magma Barrier: igneous_shield_charge_up_time_ms=4000
Herald of Blood: skill_herald_of_blood_explosion_aggravate_bleeding_chance_%=0 at every level
Plague Bearer: plague_bearer_gains_%_of_damage_from_inflicted_poisons=6
Plague Bearer: plague_bearer_maximum_stored_poison_damage x1.503..x1.500 (levels 4-20)
Galvanic Field: base_skill_effect_duration=8000
TriggeredExplosiveGrowthPlayer: spell_maximum_base_physical_damage x0.833..x1.347 (levels 1-20)
TriggeredExplosiveGrowthPlayer: spell_minimum_base_physical_damage x0.750..x1.351 (levels 1-20)
TriggeredExplosiveGrowthPlayerTwo: active_skill_base_area_of_effect_radius=25
TriggeredExplosiveGrowthPlayerTwo: support_explosive_growth_explosion_delay_X_ms=3000
TriggeredExplosiveGrowthPlayerTwo: - global_chance_to_blind_on_hit_%
TriggeredExplosiveGrowthPlayerTwo: spell_maximum_base_physical_damage x1.167..x2.024 (levels 1-20)
TriggeredExplosiveGrowthPlayerTwo: spell_minimum_base_physical_damage x1.250..x2.027 (levels 1-20)
Acrimony: skill_enemies_affected_by_non_ailment_damage_over_time_life_regeneration_rate_+%=-100
Adhesive Grenades I: - support_sticky_grenade_damage_+%_final
Ammo Conservation III: crossbow_attack_%_chance_to_not_consume_ammo=35
Arbiter's Reach: support_mothers_ward_base_duration_ms=6000
Arcane Surge: support_arcane_surge_base_duration_ms=8000
Arcane Surge: support_arcane_surge_gain_buff_on_%_of_maximum_mana_use_threshold=40
ArmourExplosionPlayer: active_skill_base_area_of_effect_radius=16
Astral Projection: - support_astral_projection_aoe_+%_final
Atziri's Allure: - support_atziri_curse_effect_+%_final
Behead I: support_executioner_gain_one_rare_monster_mod_on_kill_ms=30000
Biting Frost I: - support_biting_frost_damage_+%_final_vs_frozen_unique_enemies
Biting Frost II: - support_biting_frost_damage_+%_final_vs_frozen_unique_enemies
Blind II: blind_effect_+%=40
Blind II: - global_chance_to_blind_on_hit_%
Brutality III: - hits_ignore_enemy_monster_physical_damage_reduction_%_chance
TriggeredCatalysingDischargePlayer: cooldown=0.5 at every level
Chaos Attunement: non_skill_base_all_damage_%_to_gain_as_chaos=20
Chaos Attunement: - support_chaos_support_non_chaos_damage_+%_final
Combo Finisher I: support_combo_finisher_required_number_of_combo_stacks=6
Combo Finisher I: support_combo_finisher_damage_+%_final=40
Combo Finisher I: base_combo_stacks_decay_delay_ms=6000
Combo Finisher II: support_combo_finisher_required_number_of_combo_stacks=8
Combo Finisher II: support_combo_finisher_damage_+%_final=50
Controlled Destruction: support_controlled_destruction_spell_damage_+%_final=30
Cooldown Recovery I: support_cooldown_reduction_cooldown_recovery_+%=30
Cooldown Recovery II: support_cooldown_reduction_cooldown_recovery_+%=40
Corrosion: armour_break_for_%_of_poison_damage_over_poison_duration=30
TriggeredCraterPlayer: base_skill_effect_duration=10000
Crazed Minions: support_crazed_minions_minion_damage_+%_final_if_revived_recently=40
TriggeredDeadlyResolvePlayer: baseMultiplier x1.000..x1.193 (levels 1-20)
Double Barrel III: - support_double_barrel_crossbow_reload_speed_-%_final
TriggeredLightningDetonateDeadPlayer: active_skill_base_area_of_effect_radius=20 at every level
TriggeredLightningDetonateDeadPlayer: cooldown=0 at every level
Eternal Flame I: ignite_duration_+%=75
Eternal Flame I: - support_eternal_flame_chance_to_ignite_+%_final
Expanse: base_skill_area_of_effect_+%=100
TriggeredFanTheFlamesPlayer: storedUses=10 at every level
TriggeredFanTheFlamesPlayer: cooldown=0.2 at every level
TriggeredFanTheFlamesPlayerTwo: storedUses=10 at every level
TriggeredFanTheFlamesPlayerTwo: cooldown=0.2 at every level
Feeding Frenzy II: feeding_frenzy_minion_damage_taken_+%_final=30
Feeding Frenzy II: feeding_frenzy_minion_damage_+%_final=35
Fist of War III: ancestral_slam_interval_duration=10000
Fortress II: - support_wall_fortress_area_of_effect_+%_final
Gambleshot: - support_gambleshot_projectile_damage_+%_final
Harmonic Remnants I: remnant_pickup_range_+%=40
Harmonic Remnants II: remnant_pickup_range_+%=60
Harmonic Remnants II: - chance_%_to_create_additional_remnant
Heightened Charges: chance_%_to_double_effect_of_removing_charges=25
Holy Descent: support_holy_descent_consecrated_ground_base_duration_ms=8000
Ice Bite I: support_ice_bite_base_buff_duration=6000
Ignite I: support_ignition_chance_to_ignite_+%_final=30
Ignite I: + faster_burn_% 20
Ignite II: support_ignition_chance_to_ignite_+%_final=40
Ignite II: + faster_burn_% 25
Ignite III: support_ignition_chance_to_ignite_+%_final=50
Ignite III: faster_burn_%=30
Jagged Ground I: support_jagged_ground_base_duration_ms=8000
Morgana's Tempest: - support_approaching_storms_damage_+%_final
Nova Projectiles II: cooldown=4 at every level
TriggeredPoisonSporesPustule: baseMultiplier x1.000..x0.924 (levels 1-20)
TriggeredPoisonSporesPustule: cooldown=1 at every level
Potent Exposure: exposure_effect_+%=30
Practiced Combo: additional_combo_gain_chance_%=50
Projectile Acceleration I: support_faster_projectiles_projectile_speed_+%_final -> base_projectile_speed_+%
Projectile Acceleration II: support_faster_projectiles_projectile_speed_+%_final -> base_projectile_speed_+%
Projectile Acceleration II: - base_chance_to_pierce_%
Pursuit III: support_advancing_assault_melee_damage_+%_final_if_projectile_attack_damage_hit_in_past_2_seconds=35
Rapid Attacks II: attack_speed_+%=20
Ratha's Assault: - attack_speed_+%
Rearm I: hazard_rearm_%_chance=25
Rearm II: hazard_rearm_%_chance=35
Remnant Potency I: remnant_effect_+%=25
Remnant Potency II: remnant_delay_X_ms=5000
Remnant Potency II: remnant_effect_+%=40
Retreat III: support_retreating_assault_projectile_damage_+%_final_if_melee_hit_in_past_2_seconds=35
Ricochet I: projectile_chance_to_chain_1_extra_time_from_terrain_%=75
Ricochet II: projectile_chance_to_chain_1_extra_time_from_terrain_%=100
Rip: rip_support_buff_base_duration=8000
Searing Flame I: support_stronger_ignites_hit_damage_+%_final=-10
Searing Flame I: support_stronger_ignites_ignite_effect_+%_final=50
Searing Flame II: support_stronger_ignites_hit_damage_+%_final=-20
Searing Flame II: support_stronger_ignites_ignite_effect_+%_final=75
Spectral Volley: support_spectral_arrows_damage_+%_final_with_spectral_projectiles=-20
Spectral Volley: - support_spectral_arrows_damage_+%_final_with_non_spectral_projectiles
Splinter Totem I: - support_splinter_totem_skill_speed_+%_final_each_splinter
Splinter Totem I: - support_splinter_totem_maximum_life_+%_final_each_splinter
Splinter Totem II: - support_splinter_totem_skill_speed_+%_final_each_splinter
Splinter Totem II: - support_splinter_totem_maximum_life_+%_final_each_splinter
Stoicism I: support_no_fear_damage_+%_final_per_second_up_to_30%=4
Stoicism II: support_no_fear_damage_+%_final_per_second_up_to_30%=5
Stormfire: support_stormfire_targets_shocked_by_this_take_%_of_damage_from_ignite_as_lightning_damage=25
Streamlined Rounds: support_auto_shotgun_damage_+%_final=-50
Streamlined Rounds: support_auto_shotgun_reload_speed_+%_final=-30
Styrn's Mountain: support_knights_legacy_heavy_stun_threshold_+%_final_while_performing_action=25
Tectonic Slams: aftershock_damage_+%_final_from_support_dual_cascade_aftershocks=-35
Uul-Netol's Embrace: chaos_damage_%_dealt_as_armour_break=5
Volt: support_static_charge_charge_gain_per_metre=4
Volt: support_static_charge_maximum_charge=40
Vorana's Siege: support_voranas_siege_hit_damage_+%_final_vs_isolated_enemies=25
Window of Opportunity II: support_window_of_opportunity_perfect_timing_damage_+%_final=45
Window of Opportunity II: - gain_%_of_evasion_as_deflection_rating_on_perfect_timing_for_8_seconds
Withering Touch: - support_withering_touch_damage_+%_final
TriggeredXibaquasRendingPlayer: corpse_explosion_monster_life_permillage_fire=100
TriggeredXibaquasRendingPlayer: active_skill_base_area_of_effect_radius=20
Runeseeker's Call: 200% increased effect of Socketed Runes -> 100% increased effect of Socketed Runes
TheStarsAnswerCometPlayer: critChance=11 at every level
TheStarsAnswerCometPlayer: active_skill_base_area_of_effect_radius=10
TheStarsAnswerCometPlayer: spell_maximum_base_cold_damage x1.0193905817175
TheStarsAnswerCometPlayer: spell_maximum_base_physical_damage x1.0193905817175
TheStarsAnswerCometPlayer: spell_minimum_base_cold_damage x1.0208333333333
TheStarsAnswerCometPlayer: spell_minimum_base_physical_damage x1.0208333333333
TheStarsAnswerCometPlayer: active_skill_base_area_of_effect_radius=17
TheStarsAnswerCometPlayer: spell_maximum_base_cold_damage x0.42698706099815
TheStarsAnswerCometPlayer: spell_maximum_base_physical_damage x0.42698706099815
TheStarsAnswerCometPlayer: spell_minimum_base_cold_damage x0.42659279778393
TheStarsAnswerCometPlayer: spell_minimum_base_physical_damage x0.42659279778393
Rathpith Globe: Non-Channelling Spells have 3% increased Critical Hit Chance per 100 maximum Life -> Non-Channelling Spells have 1% increased Critical Hit Chance per 100 maximum Life
Rathpith Globe: Non-Channelling Spells deal 6% increased Damage per 100 maximum Life -> Non-Channelling Spells deal 7% increased Damage per 100 maximum Life
Nightscale: 150% increased Mana Regeneration Rate if you've dealt a Critical Hit Recently -> 100% increased Mana Regeneration Rate if you've dealt a Critical Hit Recently
Nightscale: Cannot Regenerate Mana if you haven't dealt a Critical Hit Recently -> 
Nightscale: (30-50)% increased Critical Hit Chance -> (30-40)% increased Critical Hit Chance
Seed of Cataclysm: (30-50)% increased Critical Hit Chance for Spells -> (25-40)% increased Critical Hit Chance for Spells
Tangletongue: +(5-8)% to Critical Hit Chance -> +(4-6)% to Critical Hit Chance
The Ordained: +(5-8)% to Critical Hit Chance -> +(3-7)% to Critical Hit Chance
The Ordained: (150-250)% increased Physical Damage -> (100-150)% increased Physical Damage
Rondel of Fragility: (15-30)% increased Skill Speed -> 10% increased Skill Speed
Rondel of Fragility: (20-30)% increased Critical Hit Chance -> (12-15)% increased Critical Hit Chance
Rondel of Fragility: -30% to all Elemental Resistances -> -10% to all Elemental Resistances
Rondel of Fragility: (30-50)% increased Damage -> (20-30)% increased Damage
Nebuloch: Attacks consume an Endurance Charge to Critically Hit
 -> 
Nebuloch: + (40-75)% increased Critical Hit Chance
Hinekora's Sight: +(300-600) to Accuracy Rating -> +(500-1000) to Accuracy Rating
Hinekora's Sight: +(300-600) to Evasion Rating -> +(500-1000) to Evasion Rating
Hinekora's Sight: Implicits: 2
Grants Skill: Level (1-20) Future-Past
 -> Implicits: 1

Hinekora's Sight: + Inevitable Attack Critical Hits
Coiling Bolts: critChance=9 at every level
Powertread: {variant:2,3}12% increased Critical Damage Bonus per Power Charge -> 
Powertread: + 20% chance for Remnants to be Power Charge remnants instead
The Infinite Pursuit: 
10% increased Movement Speed
 -> 
15% increased Movement Speed

The Infinite Pursuit: {range:0.5}(80-100)% increased Chance to be afflicted by Ailments when Hit
 -> 
The Infinite Pursuit: {variant:2}25% increased Movement Speed while affected by an Ailment -> 
The Infinite Pursuit: + (10-20)% increased Hazard Critical Hit Chance
The Infinite Pursuit: + 50% increased Hazard Critical Hit Damage Bonus
Seaglass Spear: weapon.CritChanceBase: 7 -> 7.5
Akoyan Spear: weapon.CritChanceBase: 7 -> 7.5
Barbarous Quarterstaff: weapon.CritChanceBase: 12 -> 13
Sinister Quarterstaff: weapon.CritChanceBase: 12 -> 13
Gothic Quarterstaff: weapon.CritChanceBase: 12 -> 13
Elegant Crossbow: weapon.CritChanceBase: 5 -> 8.5
Piercing Crossbow: weapon.CritChanceBase: 5 -> 8.5
Runeforged Sturdy Crossbow: weapon.CritChanceBase: 7 -> 5
Runemastered Dyad Crossbow: weapon.ReloadTimeBase: 0.75 -> 0.5
Runemastered Dyad Crossbow: weapon.CritChanceBase: 7 -> 10
Tidebreaker: (120-150)% increased Physical Damage -> (140-180)% increased Physical Damage
Aerisvane's Wings: (50-70)% increased Armour and Evasion -> (80-120)% increased Armour and Evasion
Aerisvane's Wings: (5-10)% increased Attack Speed -> (8-14)% increased Attack Speed
Aerisvane's Wings: {range:0.5}+(20-30) to Intelligence
 -> 
Aerisvane's Wings: Decimating Strike -> 
Aerisvane's Wings: + Gain Deflection Rating equal to 100% of missing Armour
Aerisvane's Wings: + (80-100)% increased Armour Break Duration
Aerisvane's Wings: + Break your Armour equal to 1% of Physical Damage you deal with Hits
Aerisvane's Wings: + You have Divine Strikes while your Armour is Fully Broken
Aerisvane's Wings: + Hits against you Break Armour equal to (40-60)% of Physical Damage
Alpha's Howl: +100 to Spirit -> +60 to Spirit
Apron of Emiran: (30-50)% increased Evasion and Energy Shield -> (100-150)% increased Evasion and Energy Shield
Apron of Emiran: + +(50-60) to maximum Life
Beetlebite: LevelReq: 52 -> LevelReq: 16
Beetlebite: (20-30)% increased Movement Speed -> (15-20)% increased Movement Speed
Beetlebite: 100% increased Thorns damage -> 
Beetlebite: + 50% chance to Knockback Bleeding Enemies
Beetlebite: + Adds (5-7) to (10-14) Physical Damage to Attacks
Birth of Fury: Drop Ignited Ground while moving, which lasts 8 seconds and Ignites as though dealing Fire Damage equal to 10% of your maximum Life -> 
Birth of Fury: + +(40-60) to Armour
Birth of Fury: + +25% of Armour also applies to Fire Damage
Birth of Fury: + Flammability cannot be inflicted on you
Bloodbarrier: Inflict Corrupted Blood for 5 seconds on Block, dealing 50% of
your maximum Life as Physical damage per second -> Inflict Corrupted Blood equal to 200% of your maximum Life when you Block
Bloodbarrier: + Deal Physical Damage equal to 5% of Target's Corrupted Blood when inflicting Parried
Blood Price: (80-120)% increased Armour -> (80-100)% increased Armour
Blood Price: + +(180-220) to maximum Life
Blood Price: + Attacks gain added Physical Damage equal to (25-33)% of their Life Cost
Blood Price: + Blood Magic
Briskwrap: + Every 3 seconds, Consume a Corpse in your Presence
Briskwrap: + Gain (1-3) Life Flask Charges when you Consume a Corpse
Briskwrap: + Gain (1-3) Mana Flask Charges when you Consume a Corpse
Briskwrap: + 25% chance to gain a Frenzy Charge when you Consume a Corpse
Forgotten Warden: (200-300)% increased Evasion and Energy Shield -> (150-200)% increased Evasion and Energy Shield
Gloomform: (100-150)% increased Evasion Rating -> (100-150)% increased Evasion and Energy Shield
Gloomform: You have a Smoke Cloud around you while stationary -> 
Gloomform: + Enemies in your Presence are Blinded
Gloomform: + Double Evasion Rating while Sprinting
Icetomb: {range:0.5}Gain Cold Thorns Damage equal to (10-18)% of your maximum Mana -> 
Icetomb: +(30-40)% to Cold Resistance -> +75% to Cold Resistance
Icetomb: + (120-160)% increased Armour and Energy Shield
Icetomb: + +(60-100) to maximum Mana
Idle Hands: 25% increased Attack Speed while on Full Mana -> 12% increased Skill Speed while on Full Mana
Igniferis: Recover 1 Life for every 0.2 Life Recovery -> Recover 4 Life for every 0.5 Life Recovery
Infernoclasp: +(30-50)% to Fire Resistance -> +(25-50)% to Fire Resistance
Infernoclasp: + Gain 10% of Physical Damage as Extra Fire Damage
Infernoclasp: + +(25-50)% of Armour also applies to Fire Damage
Infernoclasp: + Enemies in your Presence Gain 10% of their Physical Damage as Extra Fire Damage
Infernoclasp: + 10% of Fire Damage prevented Recouped as Life
Keelhaul: {variant:2}Life Flasks gain 0.25 charges per Second -> {variant:2}Life Flasks gain (1-2) charges per Second
Keelhaul: {variant:2}Mana Flasks gain 0.25 charges per Second -> {variant:2}Mana Flasks gain (1-2) charges per Second
Keelhaul: (-25-25)% reduced Flask Life Recovery rate -> 50% reduced Flask Life Recovery rate
Keelhaul: (-25-25)% reduced Flask Mana Recovery rate -> 50% reduced Flask Mana Recovery rate
Kingsguard: +(5-10)% to all Elemental Resistances -> +(10-15)% to all Elemental Resistances
Kingsguard: {range:0.5}+(40-60) to maximum Mana
 -> 
Kingsguard: 25% reduced Endurance Charge Duration
 -> 
Kingsguard: Recover 5% of maximum Life for each Endurance Charge consumed -> 
Kingsguard: + (70-100)% increased Armour
Kingsguard: + Deflect all Hits you take while you have Endurance Charges
Kingsguard: + -10% to amount of Damage Prevented by Deflection
Kingsguard: + Lose 1 Endurance Charge when you take Damage from a Deflected Hit
Lifesprig: Leeches 1% of maximum Life when you Cast a Spell -> 
Lifesprig: + (5-10) Life Regeneration per second if you've used a Spell Recently
Lifesprig: + After spending 200 Mana your next Plant Skill will be Overgrown
Pragmatism: (200-300)% increased Armour and Evasion -> (200-260)% increased Armour and Evasion
Pragmatism: -17% to Chaos Resistance -> +17% to Chaos Resistance
Pragmatism: Charms use no Charges -> Charms cannot be used
Pragmatism: + +(1-3) Charm Slots
Pragmatism: + Grants Wildwood Empowerment Bonuses based on your Charms
Quatl's Molt: +(17-23)% to Chaos Resistance -> +(17-31)% to Chaos Resistance
Radiant Grief: +(15-25)% to Fire Resistance -> +(25-35)% to Fire Resistance
Radiant Grief: {variant:2}Enemies in your Presence are Ignited as though dealt 200 Base Fire Damage -> 
Radiant Grief: Implicits: 1
{tags:elemental_damage,damage,elemental,fire,ailment}{base:2}{range:1}(30-50)% increased Ignite Magnitude
 -> Implicits: 0

Radiant Grief: + Increases and Reductions to Light Radius also apply to Ignite Magnitude
Radiant Grief: + +(30-50) to maximum Life
Surefooted Sigil: +(5-15) to Dexterity -> +(10-15) to Dexterity
Surefooted Sigil: + Skills which Leap into the air grant Agility when you land
Stone of Lazhwar: +(15-25)% to Block Chance while holding a Focus -> 
Stone of Lazhwar: + (20-30)% increased Mana Cost Efficiency
Stone of Lazhwar: + +5% chance to Block per 10% of Maximum Mana you have
Stone of Lazhwar: + Lose 5% of Maximum Mana when you Block
Trampletoe: {variant:2}15% increased Movement Speed -> {variant:2}20% increased Movement Speed
Thunderstep: {variant:2}{range:0.5}(10-20)% increased Movement Speed -> {variant:2}{range:0.5}(15-25)% increased Movement Speed
Thunderstep: (40-60)% increased Evasion Rating -> (80-100)% increased Evasion Rating
Thunderstep: {range:0.5}+(3-5)% to Maximum Lightning Resistance
 -> 
Thunderstep: + +(10-15) to Dexterity
Titanrot Cataphract: + Cannot be Light Stunned
Umbilicus Immortalis: (30-40)% reduced Flask Effect Duration
 -> 
Umbilicus Immortalis: Minions cannot Die while affected by a Life Flask
 -> 
Umbilicus Immortalis: (20-30)% increased Flask Charges gained -> 
Umbilicus Immortalis: + Undead Minions cannot be Killed
Umbilicus Immortalis: + Undead Minions deal 5% less Damage per 5% of maximum Life they have missing
Umbilicus Immortalis: + Life Flasks gain 0.5 charges per Second
Windscream: {variant:2}{range:0.5}(10-20)% increased Movement Speed -> {variant:2}{range:0.5}(15-20)% increased Movement Speed
Windscream: + Whispers of Doom
Xoph's Blood: + Avatar of Fire
Xoph's Blood: + (10-20)% of Non-Fire Damage taken as Fire Damage
Zerphi's Serape: LevelReq: 39 -> LevelReq: 65
Zerphi's Serape: (60-80)% increased Evasion and Energy Shield -> (210-270)% increased Evasion and Energy Shield
Zerphi's Serape: + Life Regeneration can Overflow maximum Life
Zerphi's Serape: + (-50-0)% less Life Regeneration Rate
Zerphi's Serape: + Lose 1% of Life per second while you have a Soul
Zerphi's Serape: + (2-4)% increased Life Regeneration Rate per Soul
Ab Aeterno: (15-30)% increased Movement Speed -> 30% increased Movement Speed
Arakaali's Gift: Recover Life equal to (15-20)% of Mana Flask's Recovery Amount -> Recover Life equal to (40-60)% of Mana Flask's Recovery Amount
Blackflame: Withered you inflict also increases Fire Damage taken -> Withered you inflict also increases Fire Hit Damage taken
Bristleboar: {variant:2}{range:0.5}(3-5) Life Regeneration per second
 -> 
Bristleboar: Gain 10 Rage when Critically Hit by an Enemy -> Gain 30 Rage when Critically Hit by an Enemy
Bristleboar: + +(15-20) to Maximum Rage
Bristleboar: + Rage grants 1 Life Regeneration per second
Carnage Heart: {variant:2,3}{tags:life}(100-200)% increased amount of Life Leeched
 -> 
Carnage Heart: (25-50)% increased Damage while Leeching -> 50% increased Damage while Leeching
Carnage Heart: + Leech 25% of Physical Attack Damage as Life
Corona of the Red Sun: {range:0.5}+(100-150) to Accuracy Rating
 -> 
Corona of the Red Sun: + (40-60)% increased Armour
Corona of the Red Sun: + Leech (5-15)% of Physical Attack Damage as Life against Ignited Enemies
Corona of the Red Sun: + Life Leech recovers based on your Fire damage as well as Physical damage
Coward's Legacy: + You count as on Low Life
Coward's Legacy: + 5% increased Movement Speed
Coward's Legacy: + You are Cursed with Despair
Decree of Loyalty: (200-300)% increased Armour and Energy Shield -> (100-200)% increased Armour and Energy Shield
Doryani's Prototype: + -(40-20)% to Lightning Resistance
Edyrn's Tusks: {variant:2}50% chance to inflict Bleeding on Hit
 -> 
Edyrn's Tusks: 50% reduced Slowing Potency of Debuffs on You
 -> 
Edyrn's Tusks: + Cannot be Heavy Stunned while Sprinting
Edyrn's Tusks: + Possessed by Spirit of the Boar
Empire's Grasp: {range:0.5}(10-20)% increased Global Physical Damage
 -> 
Empire's Grasp: + Sundered Armour on Knocking back enemies with Fully Broken Armour
Enfolding Dawn: +(5-15)% to all Elemental Resistances -> +(10-20)% to all Elemental Resistances
Ezomyte Peak: (10-20)% increased Area of Effect -> (15-25)% increased Area of Effect
Ezomyte Peak: + +(100-160) to Stun Threshold
Foxshade: 10% increased Movement Speed when on Full Life -> 20% increased Movement Speed when on Full Life
Foxshade: +(50-70) to Evasion Rating -> +(80-120) to Evasion Rating
Glowswarm: Mana Flasks gain (0.17-0.25) charges per Second -> Mana Flasks gain (0.3-0.5) charges per Second
Guiding Palm of the Eye: + 50% reduced Spirit
Guiding Palm of the Heart: + 50% reduced Spirit
Guiding Palm of the Mind: + 50% reduced Spirit
Headhunter: +(20-40) to Strength -> +(10-20) to Strength
Headhunter: +(20-40) to Dexterity -> +(10-20) to Dexterity
Irongrasp: {variant:2}{range:0.5}+(20-30) to Strength -> {variant:2}+100 to Strength
Irongrasp: LevelReq: 16 -> LevelReq: 45
Icefang Orbit: (10-20)% chance to Poison on Hit
 -> 
Icefang Orbit: (15-25)% increased Magnitude of Poison you inflict -> (25-35)% increased Magnitude of Poison you inflict
Immaculate Adherence: 20% reduced maximum Divinity per Corrupted Item Equipped -> 50% reduced maximum Divinity per Corrupted Item Equipped
Killjoy: LevelReq: 16 -> LevelReq: 45
Killjoy: (30-60)% increased Evasion and Energy Shield -> (70-100)% increased Evasion and Energy Shield
Killjoy: +(30-50) to maximum Life -> +(60-90) to maximum Life
Killjoy: + Gain (25-35) Life per enemy killed
Legionstride: + 20% increased Movement Speed while Sprinting
Legionstride: + 100% increased Block chance while Sprinting
Meginord's Girdle: Implicits: 2 -> Requires Level 40
Implicits: 2
Meginord's Girdle: +(10-15)% to Cold Resistance -> +(30-45)% to Cold Resistance
Meginord's Girdle: + Gain 10 Glory per second during Life Flask Effect
Meginord's Girdle: + Gain (5-30) Rage when a Life Flask Ends if you have at least 200 Strength
Midnight Braid: +(5-10)% to all Elemental Resistances -> +(10-15)% to all Elemental Resistances
Midnight Braid: + Gain Arcane Surge on using a Mana Flask
Olroth's Resolve: {version:3}Regenerate (2.5-5)% of maximum Runic Ward per second during Effect
 -> 
Olroth's Resolve: {version:3}Gain Guard equal to Current Runic Ward for 10 seconds when Effect ends -> {version:3}Lose 50% of Current Runic Ward when effect ends to gain 200% of that amount as Guard for 10 seconds
Palm of the Dreamer: + 100% reduced Spirit
Redemption: Gain 1 Explosive Rhythm every (2-3) times -> Gain 1 Explosive Rhythm every (1-2) times
Redflare Conduit: + (80-100)% increased Evasion and Energy Shield
Redflare Conduit: + +3 to Maximum Power Charges
Revered Resin: Life Flasks gain (0.17-0.25) charges per Second -> Life Flasks gain (0.3-0.5) charges per Second
The Knight-errant: Iron Reflexes -> 
Reverie: (40-60)% less Life Flask Recovery -> (60-70)% less Life Flask Recovery
Ryslatha's Coil: (30-40)% less minimum Physical Attack Damage -> 30% less minimum Physical Attack Damage
Sacred Flame: + 50% reduced Spirit
The Adorned: {variant:2}(0-150)% increased Effect of Jewel Socket Passive Skills -> {variant:2}(13-127)% increased Effect of Jewel Socket Passive Skills
The Adorned: + (3-29)% increased Effect of Jewel Socket Passive Skills containing Corrupted Rare Jewels
The Brass Dome: -(5-1)% to all Maximum Elemental Resistances -> -(10-5)% to all Maximum Elemental Resistances
The Sentry: {variant:2}+(30-50) to Accuracy Rating
 -> 
The Sentry: +20% to Fire Resistance -> +(20-30)% to Fire Resistance
The Sentry: + Your Ignites deal Damage 10% faster per Ignite you have inflicted Recently, up to a maximum of 200%
The Taming: Wind Skills which can be boosted by Elemental Ground Surfaces count
as being boosted by Ignited, Shocked, and Chilled Ground -> Wind Skills which can be boosted by Elemental Ground Surfaces have a (25-50)% chance to count as being boosted by Ignited Ground
Wind Skills which can be boosted by Elemental Ground Surfaces have a (25-50)% chance to count as being boosted by Shocked Ground
Wind Skills which can be boosted by Elemental Ground Surfaces have a (25-50)% chance to count as being boosted by Chilled Ground
The Unborn Lich: {variant:10}{desecrated}(20-30)% chance to inflict Bleeding on Hit -> {variant:10}{desecrated}(40-50)% increased Pin Buildup
Treefingers: + Ignore Strength requirements of main hand Weapon
Venopuncture: (10-20)% chance to inflict Bleeding on Hit
 -> 
Venopuncture: + Bleeding Enemies you Kill with Hits Shatter
Splinter of Lorrata: Any number of Poisons from this Weapon can affect a target at the same time -> Poison you inflict is Necrotic
Against the Darkness: Notable Passive Skills in Radius also grant +(8-12) to Spirit -> Notable Passive Skills in Radius also grant +(6-8) to Spirit
Dustbloom: + (10-50)% increased Recoup Speed
Dustbloom: + (10-50)% increased Life and Mana Regeneration Rate
Dustbloom: + (10-50)% increased Flask Recovery Rate
Dustbloom: + (10-50)% increased Energy Shield Recharge Rate
Bleak Crossbow: weapon.ReloadTimeBase: 0.8 -> 1
Dyad Crossbow: weapon.ReloadTimeBase: 1.1 -> 0.8
Desolate Crossbow: weapon.ReloadTimeBase: 0.8 -> 1
Engraved Crossbow: weapon.ReloadTimeBase: 0.8 -> 0.6
Gemini Crossbow: weapon.ReloadTimeBase: 1.1 -> 1.1
Painted Crossbow: weapon.ReloadTimeBase: 0.8 -> 0.6
Runeforged Bombard Crossbow: weapon.ReloadTimeBase: 0.75 -> 0.65
Runeforged Dyad Crossbow: weapon.ReloadTimeBase: 1.1 -> 0.8
Twin Crossbow: weapon.ReloadTimeBase: 1.1 -> 0.8
Varnished Crossbow: weapon.ReloadTimeBase: 0.8 -> 0.6
Tense Crossbow: req.level: nil -> 5
Conqueror Plate: req.level: 68 -> 67
Corvus Mantle: req.level: 68 -> 67
Enlightened Robe: req.level: 68 -> 67
Blacksteel Tower Shield: req.level: 65 -> 61
Death Mask: req.level: 65 -> 61
Dueling Wand: req.level: 65 -> 61
Engraved Bracers: req.level: 65 -> 61
Exquisite Vest: req.level: 65 -> 61
Giant Maul: req.level: 65 -> 61
Havoc Raiment: req.level: 65 -> 61
Heavy Bow: req.level: 65 -> 61
Helix Spear: req.level: 65 -> 61
Heroic Armour: req.level: 65 -> 61
Magus Tiara: req.level: 65 -> 61
Ornate Gauntlets: req.level: 65 -> 61
Revered Vestments: req.level: 65 -> 61
Torment Club: req.level: 65 -> 61
Utility Wraps: req.level: 65 -> 61
Wyrm Quarterstaff: req.level: 65 -> 61
Sanctified Staff: req.level: 56 -> 58
Execratus Hammer: req.level: 55 -> 57
Paralysing Staff: req.level: 52 -> 54
Stratified Targe: req.level: 46 -> 45
Voltfang Talisman: req.level: 46 -> 45
Pyromantic Pact: Maximum Mana is replaced by twice as much Maximum Infernal Flame -> 
Pyromantic Pact: Gain Infernal Flame instead of spending Mana for Skill costs -> 
Pyromantic Pact: Take maximum Life and Energy Shield as Fire Damage when Infernal Flame reaches maximum -> 
Pyromantic Pact: Lose all Infernal Flame on reaching maximum Infernal Flame -> 
Pyromantic Pact: 25% of Infernal Flame lost per second if none was gained in the past 2 seconds -> 
Pyromantic Pact: + Gain 5% of Damage as Extra Fire Damage
Beidat's Gaze: Reserves 25% of Life -> Reserves 33% of Life
Beidat's Hand: Reserves 25% of Life -> Reserves 33% of Life
Beidat's Will: Reserves 25% of Life -> Reserves 33% of Life
Altered Flesh: 20% of Physical Damage taken as Chaos Damage -> 15% of Physical Damage taken as Fire Damage
Bringer of Flame: All Damage from you and Allies in your Presence -> 
Bringer of Flame: contributes to Flammability and Ignite Magnitudes -> 
Grinning Immolation: Become Ignited when you deal a Critical Hit, taking 15% of your maximum Life and Energy Shield as Fire Damage per second -> 
Grinning Immolation: 50% more Critical Damage Bonus -> 
Seething Body: Gain Elemental Archon when you cast a Spell while on High Infernal Flame -> 
Seething Body: Elemental Archon does not expire while on High Infernal Flame -> 
Seething Body: Lose Elemental Archon on reaching maximum Infernal Flame -> 
Earthbreaker: 25% chance for Slam Skills you use yourself to cause an additional Aftershock -> 35% Surpassing chance for Slam Skills you use yourself to cause an additional Aftershock
I am the Blizzard...: Gain 10% of Damage as Extra Cold Damage -> Gain 15% of Damage as Extra Cold Damage
I am the Thunder...: Gain 10% of Damage as Extra Lightning Damage -> Gain 15% of Damage as Extra Lightning Damage
...and Protect me from Harm: 35% less Evasion Rating -> 25% less Evasion Rating
Gore Spike: 1% increased Critical Damage Bonus per 50 current Life -> 
Blood Barbs: Elemental Damage also Contributes to Bleeding Magnitude -> 
Blood Barbs: Bleeding you inflict on Cursed targets is Aggravated -> 
Sanguine Tides: Flasks do not recover Life -> 
Sanguine Tides: Gain 1 Life Flask Charge per 2% Life spent -> 
Sanguine Tides: On Hitting an Enemy while a Life Flask is at full Charges, 40% of its Charges are consumed -> 
Sanguine Tides: Gain 1% of damage as Physical damage for 5 seconds per Charge consumed this way -> 
Chayula's Gift: + 20% of Physical Damage taken as Chaos Damage
Inner Turmoil: Gain 1 Volatility on inflicting an Elemental Ailment -> 
Inner Turmoil: Take no Damage from Volatility -> 
Turtle Charm: You take 20% of damage from Blocked Hits -> You take 15% of damage from Blocked Hits
Wooden Wall: 20% of Damage from Hits is taken from your nearest Totem's Life before you -> 30% of Damage from Hits is taken from your nearest Totem's Life before you
Block Chance: 6% increased Block chance -> 8% increased Block chance
Block Chance: 6% increased Block chance -> 8% increased Block chance
Harmony Within: + 50% increased Cost Efficiency of Skills used by Totems
First Sting: 30% chance to Poison on Hit against Enemies that are not Poisoned -> 50% chance to Poison on Hit against Enemies that are not Poisoned
First Sting: 80% increased Magnitude of Poison you inflict on targets that are not Poisoned -> 30% increased Magnitude of Poison you inflict on targets that are not Poisoned
Whoever Pays Best: There is no Limit on the number of Banners you can place -> 
Whoever Pays Best: + Skills can store up to double their maximum Glory
Running Assault: 30% less Movement Speed Penalty from using Skills while moving -> 40% less Movement Speed Penalty from using Skills while moving
Sustainable Practices: 50% of Evasion Rating also grants Elemental Damage reduction -> 60% of Evasion Rating also grants Elemental Damage reduction
Pain Attunement: 30% less Critical Damage Bonus when on Full Life -> 
Pain Attunement: 30% more Critical Damage Bonus when on Low Life -> 
Pain Attunement: + Deal 20% more Damage for 8 seconds when you are Hit by an Enemy when on Low Life
Pain Attunement: + Hits against you have 50% more Critical Damage Bonus
Unwavering Stance: Cannot Dodge Roll or Sprint -> 
Unwavering Stance: + Hits you take while Sprinting build up 35% Heavy Stun instead of Heavily Stunning
Unwavering Stance: + Sprint bonus is halved
Dance with Death: 25% more Skill Speed while Off Hand is empty and you have -> 
Dance with Death: a One-Handed Martial Weapon equipped in your Main Hand -> 
Dance with Death: + Hits with Parry Heavily Stun Enemies unless you have Danced with Death
Dance with Death: + Gain Danced with Death when you Heavily Stun with Parry for 2 seconds per Monster Power
Dance with Death: + Hits taken while using Parry Heavily Stun you, unless you started using Parry in the past 0.5 seconds
Dance with Death: + Using Parry causes 20% Heavy Stun buildup on you
Growing Peril: 1% increased Chaos Damage over Time per Volatility -> 1% increased Chaos Damage over Time per Capped Chaos Resistance
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Life Recoup: 3% of Damage taken Recouped as Life -> 4% of Damage taken Recouped as Life
Mana Recoup: 3% of Damage taken Recouped as Mana -> 4% of Damage taken Recouped as Mana
Mana Recoup: 3% of Damage taken Recouped as Mana -> 4% of Damage taken Recouped as Mana
Mana Recoup: 3% of Damage taken Recouped as Mana -> 4% of Damage taken Recouped as Mana
Energy Shield Recoup: 3% of Elemental Damage taken Recouped as Energy Shield -> 4% of Elemental Damage taken Recouped as Energy Shield
Energy Shield Recoup: 3% of Elemental Damage taken Recouped as Energy Shield -> 4% of Elemental Damage taken Recouped as Energy Shield
Energy Shield Recoup: 3% of Elemental Damage taken Recouped as Energy Shield -> 4% of Elemental Damage taken Recouped as Energy Shield
Physical Damage and Life Recoup: 3% of Physical Damage taken Recouped as Life -> 4% of Physical Damage taken Recouped as Life
misc: BleedPercentBase: 0.15 -> 0.3
misc: BleedDurationBase: 5 -> 8
misc: PoisonDurationBase: 2 -> 4
misc: IgniteDurationBase: 4 -> 5
```

## New or changed risky wording (read first)
```
49 flagged lines (PoB 0.23.1, patch 0_5)
by group: A 5, B 10, D 13, E 4, F 6, G 8, H 1, J 6
  [6] AB    gem        Spell Totem                      Socketed Skills deal 20% more
damage per Power Charge Consumed  (PoB can't calculate)
  [5] A     gem        Spark                            Projectiles fired at the same time can Hit the same
target no more than once per second  (PoB can't calculate)
  [5] A     gem        Spark                            Projectiles fired at the same time can Hit the same
target no more than once per second  (PoB can't calculate)
  [5] A     gem        Twister                          Twisters fired at the same time can Hit the same
target no more than once per second  (PoB can't calculate)
  [5] E     gem        Unleash                          Empowered Spell Repeats 2 times  (PoB can't calculate)
  [5] E     gem        Unleash                          Supported Skills Repeat 1 time per Seal broken  (PoB can't calculate)
  [4] AB    gem        Spiral Volley                    60% more Damage per Frenzy Charge Consumed
  [3] D     gem        Ferocious Roar                   Empowered Attacks Break 4302 Armour on Hit  (PoB can't calculate)
  [3] E     gem        Unleash                          Augment yourself with temporal magic for a short duration, Empowering the next Repeatable Spell you cast to Re
  [3] E     gem        Unleash                          Supports Repeatable Spells you cast yourself, Sealing them over time. The Seals are broken when cast, each cau
  [3] F     support    Accelerated Growth II            Explosion occurs after 3 seconds  (PoB can't calculate)
  [3] D     support    Practiced Combo                  Supported Strike Skills have a 50% chance to build an additional Combo on Hit  (PoB can't calculate)
  [3] F     support    Xibaqua's Rending                Explosion deals base Fire Damage equal to 10% of the Corpse's Maximum Life  (PoB can't calculate)
  [3] DG    unique     Bloodbarrier                     Inflict Corrupted Blood equal to 200% of your maximum Life when you Block
  [3] DG    unique     Stone of Lazhwar                 Lose 5% of Maximum Mana when you Block
  [2] B     ascendancy I am the Blizzard... (Invoker)   Gain 15% of Damage as Extra Cold Damage
  [2] B     ascendancy I am the Thunder... (Invoker)    Gain 15% of Damage as Extra Lightning Damage
  [2] B     ascendancy Pyromantic Pact (Infernalist)    Gain 5% of Damage as Extra Fire Damage
  [2] D     keystone   Pain Attunement                  Deal 20% more Damage for 8 seconds when you are Hit by an Enemy when on Low Life
  [2] J     keystone   Unwavering Stance                Hits you take while Sprinting build up 35% Heavy Stun instead of Heavily Stunning
  [2] G     unique     Birth of Fury                    Flammability cannot be inflicted on you
  [2] J     unique     Coward's Legacy                  You count as on Low Life
  [2] G     unique     Edyrn's Tusks                    Cannot be Heavy Stunned while Sprinting
  [2] H     unique     Idle Hands                       12% increased Skill Speed while on Full Mana
  [2] B     unique     Infernoclasp                     Gain 10% of Physical Damage as Extra Fire Damage
  [2] B     unique     Infernoclasp                     Enemies in your Presence Gain 10% of their Physical Damage as Extra Fire Damage
  [2] D     unique     Kingsguard                       Lose 1 Endurance Charge when you take Damage from a Deflected Hit
  [2] J     unique     Powertread                       20% chance for Remnants to be Power Charge remnants instead
  [2] G     unique     Pragmatism                       Charms cannot be used
  [2] B     unique     Rathpith Globe                   Non-Channelling Spells deal 7% increased Damage per 100 maximum Life
  [2] J     unique     The Taming                       Wind Skills which can be boosted by Elemental Ground Surfaces have a (25-50)% chance to count as being boosted
  [2] J     unique     The Taming                       Wind Skills which can be boosted by Elemental Ground Surfaces have a (25-50)% chance to count as being boosted
  [2] J     unique     The Taming                       Wind Skills which can be boosted by Elemental Ground Surfaces have a (25-50)% chance to count as being boosted
  [2] G     unique     Titanrot Cataphract              Cannot be Light Stunned
```

## Skills whose damage moved
```
73 of 158 skills moved 5%+ (round-1 builds, no passive tree: passive changes don't show)
   +3279%  Flameblast                       88,628 ->  2,994,623
    +424%  Shockburst Rounds                24,400 ->    127,758
    +186%  Eye of Winter                     1,592 ->      4,548
    +159%  Lightning Conduit                11,836 ->     30,604
     +97%  Snap                            122,153 ->    240,729
     +75%  Twister                           6,717 ->     11,783
     -58%  Wind Blast                       36,927 ->     15,403
     +57%  Flash Grenade                     4,443 ->      6,978
     +50%  Tornado                          16,691 ->     25,036
     +50%  Escape Shot                      17,609 ->     26,393
     -48%  Grim Pillars                     53,560 ->     27,968
     +48%  Detonate Dead                    50,873 ->     75,157
     +46%  Arc                              65,374 ->     95,228
     +44%  Oil Grenade                       5,668 ->      8,153
     -35%  Wolf Pack                        17,165 ->     11,112
     +29%  Artillery Ballista                1,343 ->      1,731
     +28%  Plasma Blast                     85,218 ->    109,294
     +28%  Siege Ballista                    2,185 ->      2,795
     +28%  Snipe                             5,765 ->      7,355
     -24%  Skeletal Reaver                   8,345 ->      6,317
     +24%  Coiling Bolts                    68,837 ->     85,017
     +21%  High Velocity Rounds             11,265 ->     13,675
     -21%  Unearth                          23,370 ->     18,451
     +20%  Rake                              7,319 ->      8,791
     +20%  Skyfall                          64,098 ->     76,644
     -20%  Whirling Assault                 11,322 ->      9,113
     +19%  Wing Blast                       10,654 ->     12,723
     +18%  Cluster Grenade                   3,779 ->      4,465
     +18%  Rolling Magma                    26,725 ->     31,513
     +17%  Disengage                         7,241 ->      8,492
     +17%  Cross Slash                      10,462 ->     12,266
     -15%  Lightning Spear                  22,583 ->     19,284
     +15%  Hexblast                         53,241 ->     60,978
     -14%  Explosive Spear                  11,958 ->     10,237
     +13%  Gathering Storm                  18,945 ->     21,489
     +13%  Shield Wall                      13,892 ->     15,696
     +13%  Skeletal Brute                   13,844 ->     15,619
     +13%  Ball Lightning                   60,052 ->     67,661
     -13%  Magnetic Salvo                    9,498 ->      8,298
```

## Payoffs (skills that jump under one enemy condition)
```
166 skills scanned; 1078 skill x condition gains of 5%+
Payoffs (gain well above what that condition gives every skill): combo halves, and Breaker leads if huge:
  +  114% (+114% above usual)  Siege Cascade                when enemy is Pinned
  +  105% (+105% above usual)  Skeletal Reaver              when enemy is ArmourBroken
  +  101% (+101% above usual)  Siege Cascade                when enemy is Electrocuted
  +  101% (+101% above usual)  Siege Cascade                when enemy is Frozen
  +  101% (+101% above usual)  Siege Cascade                when enemy is HeavyStunned
  +  101% (+101% above usual)  Siege Cascade                when enemy is Immobilised
  +  100% (+100% above usual)  Dark Effigy                  when enemy is Poisoned
  +   83% (+83% above usual)  Wolf Pack                    when enemy is ArmourBroken
  +   58% (+58% above usual)  Skeletal Sniper              when enemy is ArmourBroken
  +   52% (+52% above usual)  Detonate Dead                when enemy is Moving
  +   68% (+48% above usual)  Lightning Conduit            when enemy is OnShockedGround
  +   68% (+48% above usual)  Lightning Conduit            when enemy is Shocked
  +   48% (+48% above usual)  Skeletal Brute               when enemy is ArmourBroken
  +   47% (+47% above usual)  Unearth                      when enemy is ArmourBroken
  +   45% (+45% above usual)  Rake                         when enemy is Moving
  +   43% (+43% above usual)  Raise Zombie                 when enemy is ArmourBroken
  +   43% (+43% above usual)  Flash Grenade                when enemy is Moving
  +   42% (+42% above usual)  Cluster Grenade              when enemy is Moving
  +   39% (+39% above usual)  Oil Grenade                  when enemy is Moving
  +   36% (+36% above usual)  Detonate Living              when enemy is ArmourBroken
  +   33% (+33% above usual)  Cackling Companions          when enemy is Pinned
  +   33% (+33% above usual)  Summon Spectre               when enemy is Pinned
  +   33% (+33% above usual)  Tamed Companion              when enemy is Pinned
```

## Unique lines PoB can't read yet (new since last run; results on these uniques may be wrong)
```
59 unreadable unique lines new since the last run (212 uniques have some):
  Infernoclasp: Enemies in your Presence Gain 10% of their Physical Damage as Extra Fire Damage
  Infernoclasp: 10% of Fire Damage prevented Recouped as Life
  Meginord's Girdle: Gain 10 Glory per second during Life Flask Effect
  Meginord's Girdle: Gain (5-30) Rage when a Life Flask Ends if you have at least 200 Strength
  The Taming: Wind Skills which can be boosted by Elemental Ground Surfaces have a (25-50)% chance to count as being boosted by Ignited Ground
  The Taming: Wind Skills which can be boosted by Elemental Ground Surfaces have a (25-50)% chance to count as being boosted by Shocked Ground
  The Taming: Wind Skills which can be boosted by Elemental Ground Surfaces have a (25-50)% chance to count as being boosted by Chilled Ground
  Redemption: Gain 1 Explosive Rhythm every (1-2) times you use a Grenade Skill
  Arakaali's Gift: Recover Life equal to (40-60)% of Mana Flask's Recovery Amount when used
  Edyrn's Tusks: Possessed by Spirit of the Boar
  Zerphi's Serape: Life Regeneration can Overflow maximum Life
  Zerphi's Serape: Lose 1% of Life per second while you have a Soul
  Zerphi's Serape: (2-4)% increased Life Regeneration Rate per Soul
  Blackflame: Withered you inflict also increases Fire Hit Damage taken
  Treefingers: Ignore Strength requirements of main hand Weapon
  The Infinite Pursuit: 50% increased Hazard Critical Hit Damage Bonus
  Venopuncture: Bleeding Enemies you Kill with Hits Shatter
  Bloodbarrier: Inflict Corrupted Blood equal to 200% of your maximum Life when you Block
  Bloodbarrier: Deal Physical Damage equal to 5% of Target's Corrupted Blood when inflicting Parried
  Pragmatism: Charms cannot be used
  Pragmatism: Grants Wildwood Empowerment Bonuses based on your Charms
  Blood Price: Attacks gain added Physical Damage equal to (25-33)% of their Life Cost
  Corona of the Red Sun: Leech (5-15)% of Physical Attack Damage as Life against Ignited Enemies
  Xoph's Blood: (10-20)% of Non-Fire Damage taken as Fire Damage
  Immaculate Adherence: 50% reduced maximum Divinity per Corrupted Item Equipped
  Hinekora's Sight: Inevitable Attack Critical Hits
  Igniferis: Every 4 seconds, Recover 4 Life for every 0.5 Life Recovery per second from Regeneration
  Lifesprig: (5-10) Life Regeneration per second if you've used a Spell Recently
  Lifesprig: After spending 200 Mana your next Plant Skill will be Overgrown
```
