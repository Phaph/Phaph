<!-- Source: GGG's official notes, https://pathofexile2.com/community/post/683 , fetched 2026-12-08 ~03:05 UTC by the Whetstone server session (headless Chromium, page text). Kyle: official notes only. -->

Skill Changes

The Hooded One can now reshape your skill and support gems in exchange for gold, turning them into an uncut gem of the matching type and level. Gems that cannot be crafted using an uncut gem cannot be reshaped.

Total Attack Time has been removed from all Skills that previously had it, and replaced with Added Attack Time. This allows these skills to gain full benefits from global attack speed modifiers, while maintaining the goal of reducing the impact of your weapon on their attack speed. As a result of this change, a small number of travel skills now have a minimum attack time. These value are not expected to be reached by normal builds, and are solely to prevent these skills from being able to move at an unreasonable speed on builds with extremely high attack speed. Details of these changes are provided for each affected skill below.

Player Skill cooldowns have had their functionality adjusted:

Most skills with cooldowns are now put on cooldown when their effect begins, rather than immediately when you begin to use the skill. This means being interrupted no longer puts a skill on cooldown.

Bypassing a skill's cooldown now also restarts its cooldown.

Improved and standardised some stat descriptions relating to cooldowns.

Animation-driven movement in player skills, such as stepping towards enemies to hit them or jumping into the air to slam, has been reworked. Its behaviour has been changed in the following ways:

The movement can now pathfind around obstacles (in cases where it previously couldn't), reducing cases of getting stuck on small pieces of terrain or other enemies.

The distance travelled now scales up with the player's movement speed modifiers, if the movement begins at the start of the skill use and is in a similar direction to the direction the player was moving before starting the skill. This prevents the abrupt loss of momentum many of these skills previously suffered when used while moving at high speeds. The effect of movement speed on the distance travelled is highest at the beginning of the skill, and scales down as the skill progresses (though the details are different for each skill).

The distance travelled now scales down based on the skill's use speed, reducing cases where spamming some attacks with significant inbuilt movement could be faster than running at high attack speeds. Many melee attacks already had this behaviour, and those have not been adjusted further.

None of the above changes apply to dashes, teleports, large leaps, and other cases where the movement is a major part of the skill (though most of these already pathfind around obstacles).

All Wind skills which can gain benefits from Elemental Ground Surfaces can now gain benefits from all three Elements at once.

Spirit Strikes (such as those created by ancestrally boosted strikes) have been reworked in order to fix a number of bugs and allow them to be used in a greater variety of circumstances. Among other changes, they are now always created rather than requiring an enemy to target, and now attack shortly after the player rather than at the exact same time.

Ancestrally boosted strikes now create 2 Ancestors with much improved behaviour across the game, often allowing you to hit the same target. Ancestors deal damage as if they were you, but deal 50% Less Damage.

Channelled strike skills can now be Ancestrally Boosted. The spirit will channel the skill for as long as the player did, capped by the skill's sustain time for sustained skills.

Skills with a usage condition (such as a Glory requirement) can no longer be used by the ancestral spirits from Ancestral Boost.

Generating Energy with Skills modified by the percentage of the enemy's Ailment Threshold is now accurate to it's description, and the percentage is capped at 100%, resulting in the maximum base Energy generated per instance of Energy generation being equal to Monster Power of the target. Previously, scaling damage beyond a certain point relative to enemy Ailment Threshold resulted in generating more Energy.

The costs of skills used by Totems now must be spent by the player each time they are used.

Objects which use your skills for you, such as totems, use the cooldowns from your skill when they use them, rather than having their own independent cooldowns for using your skill. These objects can also consume your charges or infusions for those skills.

Inherently Triggered Skills and Supports which had 0 Mana Cost now have no Cost. Previously this caused sources of added costs (Mana, Life cost, Rage) to apply to these Triggered Skills. The following Skills and Supports are affected by this change: Accelerated Growth, Armour Explosion, Battershout, Blood Explosion, Bone Shrapnel Explosion, Brambleslam, Burning Inscription, Bursting Fen Toads, Caltrops, Catalysing Discharge, Charged Mark Support, Corrupted Cry, Coursing Current, Crash Lightning, Crater, Creeping Chill, Dark Consequences, Deadly Resolve, Decompose, Electromagnetism, Elemental Discharge, Elemental Surge, Embrace The Fall, Empowered Sparks, Fan the Flames, Fiery Death, Fiery Reclamation, Flame Pillar, Fortifying Cry, Fragment Self, Gale Force, Grim Resurrection, Grisly Pyre, Haemocrystals, Hailstorm, Ice Fragments, Iron Ward, Living Lightning, Mana Flare, Meteor, Molten Shower, Plague Bearer, Plague Burst, Poison Spores, Profane Decay, Quill Burst, Righteous Descent, Shattering Spite, Skittering Stone, Soaring Midnight, Starborn Onslaught, Starfall, Static Shocks, Summon Wolf, Tawhoa's Vengeance, Twisted Pact, Valako's Charge, Volcanic Eruption, and Volcanic Steps.

Aftershocks of Molten Fissures (from skills such as Volcanic Fissure or Forge Hammer) can now hit the same target multiple times if multiple fissures aftershock underneath them at the same time. Branching fissures are part of the same fissure for this purpose.  

The minimum time between Molten Fissure aftershocks is now 0.5 seconds (previously 0.2 seconds), and all skills which create Molten Fissures now deal 70% less damage with Aftershocks.

Added a new Undead type to Minion Skills that are in the Undead monster category. They are currently as follows: Raise Zombie, Soul Crystal, Summon Skeleton Arsonist, Summon Skeleton Brute, Summon Skeleton Cleric, Summon Skeleton Frost Mage, Summon Skeleton Reaver, Summon Skeleton Sniper, Summon Spectre, Summon Skeleton Storm Mage, Summon Skeleton Warrior, and Unearth.

Minion damage calculations have been standardised and unified, fixing a number of issues with Spectres and Tamed Beasts. Two of the bugs fixed have significant balance impacts:

Calculations intended to set the base Physical Attack Damage of a Spectre or Tamed Beast were instead applying to all of their damage. Fixing this means that Spectres and Tamed Beasts now deal much less damage with Spells and gain much less benefit from flat added damage to Attacks — approximately 25% less at gem level 10, 55% less at gem level 20, and 70% less at gem level 30.

High-power Minions are intended to gain more benefit from flat added Attack Damage than weaker ones. Due to an unrelated bug, this was not applying to Spectres and Tamed Beasts. This has now been fixed, which has a minor effect in most cases but significantly counteracts the previous bugfix for high-power attack Spectres and Tame Beasts. For example, Quadrillas gain 100% more added damage, and the Mighty Silverfist gains 363% more!

Upgrading the level of a Skill that Summons Minions now explicitly states that the base stats of those Minions will be improved.

Gem Quality of Persistent Minion gems now also applies to the skills these Minions use when commanded, instead of only affecting the Persistent skill the player uses to summon the Minion.

Parry and Raise Shield now have inherent gem level scaling from level 1 to 20, previously these skills only had one level. Existing items are unaffected by this change.

Persistent buff skills granted by items no longer allow an additional copy of the skill to be active. Previously possible if, for example, the character had a Persistent buff gem equipped granting the same skill as granted by the item.

Using a Limit skill when the number of active objects from that skill is over the skill's limit now only removes objects equal to the number of new objects created, rather than removing objects until the skill's Limit has been reached. This makes using multiple different skills with different values of a shared Limit more forgiving. Totem Limit is unaffected by this change, as Totems already behaved this way.

Poison clouds no longer detonate when they are touching an ignited enemy.

Sundered Armour and Riven Armour now refresh the duration of Fully Broken Armour on targets when applied, and inherit the duration of that Fully Broken Armour (previously these effects expired either when the Fully Broken Armour expired, or after 6 seconds).

Broken Stance now refreshes the duration of the existing Daze on targets when applied, and inherits the duration of that Daze (previously lasted 60 seconds or until the Daze Debuff ended, and did not refresh the Daze duration).

Bow Skill Changes

Detonating Arrow: Base Mana cost has been reduced by 20%.

Electrocuting Arrow: Now has "Hits against Targets with Attached Rods gain 20% of Damage as Extra Lightning Damage" by default.

Escape Shot: Now has 0.4 seconds Added Attack Time (previously 0.4 seconds Total Attack Time). Travel distance reduced by 15%. Now has a minimum use time of 0.5 seconds. Ice Fragments now deal 60-245% damage (previously 60-187%).

Gas Arrow: Gas Cloud now applies a Necrotic Poison. The Explosion now deals 307-876% Attack Damage at gem levels 7-20 (previously 147-281%), and the Gas Cloud now deals 273–779% Attack Damage (previously 115-218%).

Ice Shot: Now offered as a Tier 5 Skill Gem. The Shards Projectile count is no longer able to be modified. Shards now fire 7 Projectiles at all levels (previously 8-11 at gem levels 9-20).

Ice Tipped Arrows: Now offered as a Tier 9 Skill Gem. Ice Fragments can now only trigger once per enemy per skill use.

Lightning Arrow: Attack speed is now 100% of base (previously 90%).

Poisonburst Arrow: Poison duration is 4 seconds (previously 3).

Pustules, created by Toxic Domain and Poison Spores Support: no longer predict how much Poison damage the target would take from a Poison at the moment it's applied, and instead gain bonuses over time as the target takes damage from that Poison normally. The amount of Poison damage the target takes is restricted as normal by the maximum number of Poisons that can be affecting the target, which these Pustules previously effectively bypassed. Modifiers on the target that increase the damage taken from Poison, such as being Shocked or lowering Chaos Resistance, will therefore affect how quickly the Pustules grow. This also means Poisons already on the target before a Pustule is applied can affect its growth.

Rain of Arrows: Now fires Arrows more frequently when consuming a Frenzy Charge. The targeting behaviour has also been improved for where Arrows land.

Snipe: Now has Does not break Stealth until released. Base Mana cost has been reduced by 50%. Icy Blast Explosions now deal 484-2337% Attack Damage at gem levels 3-20 (previously 764-3067%), and no longer has 33-50% More damage with Hits for Explosions originating from a Unique Enemy. Snipe, like other Freeze Consumption skills, can now consume Freezes multiple times on Rare and Unique Enemies.

Sniper's Mark: Now grants 1 Frenzy Charge when the Mark is consumed on a Normal or Magic monster, 2 when Consumed on a Rare monster, and 3 when Consumed on a Unique monster.

Spiral Volley: Now has +0.4 seconds Added Attack Time instead of +0.4 seconds Total Attack Time. Now has 60% more Damage per Frenzy Charge Consumed (previously 30%). Now Chains 2 times per Frenzy Charge Consumed (previously 1).

Stormcaller Arrow: Now has an Attack Speed of 90% of Base (previously 80%). Bolt now deals 110-367% damage at Gem level 3-20 (previously 109-281%).

Toxic Domain: Plant skills are now overgrown when performed from within Toxic Bloom.

Toxic Domain: Toxic Pustule explosion now deals 89-138% damage at Gem levels 13-20 (previously 84-119%). Life Regeneration while in the domain is now 52.87-81.67 life per second (previously 27.27—41.67).The Pustule Explosion has also been changed to allow for smoother progression when gaining gem levels. Previously the per level poison damage required for the pustules to detonate faster could result in players forgoing levelling up their Toxic Domain as pustules would take too long to Detonate. While this can still occur this has been significantly improved.

Toxic Growth: Now fires 4 Pustules (previously 5) with a limit of 12 (previously 5). Also now has a mana cost of 16-64 (previously 24-98). The Pustule Explosion now Deals 45-93% Attack Damage at gem levels 5-20 (previously 46-100%). Quality now grants 0-20% more magnitude of Poisons inflicted (Fires +0-1 Pustule and Limit +0-1 Pustule). The Pustule Explosion has been changed to allow for smoother progression when gaining gem levels. Previously the per level poison damage required for the pustules to detonate faster could result in players forgoing levelling up their Toxic Growth as pustules would take too long to Detonate. While this can still occur this has been significantly improved.

Vine Arrow: Vines duration is 12 seconds (previously 8 seconds). Poisoning the Plant causing it to deal additional Chaos Damage per second equal to 50% of Poison Damage per Second now scales up to 67% of Poison Damage per second at Level 20.

Crossbow Skill Changes

Crossbow skills have been reworked in order to make the combinations between the skills more satisfying, improving the relationship between grenades and bolts, and in general making the bolts feel more worthwhile.

Crossbow Ammo Skills now continue to reload in the background while using another ammo skills. This makes them easier to use as a combo.

Crossbow Ammo Skills now pay their costs on skill use (previously on reload).

Grenades now consume 1 cooldown per grenade that is fired from the crossbow, and additional grenades are now fired as a quick barrage of grenades instead alongside each other. This change should be taken in combination with the fact that there are new ways to invest in cooldowns and a new reservation skill to recover grenade cooldowns as well.

Artillery Ballista: Bolts now deal 29-52% of base Attack Damage at gem levels 7-20 (previously 24-40%). Now has 35% less Life.

Cluster Grenade: Now consumes 5 heat (previously 15).

Fragmentation Rounds: No longer has 50% More Damage with Hits for Explosions originating from a Unique enemy

Explosive Grenade: Now consumes 5 heat (previously 15).

Explosive Shot: Now causes an explosion when hitting Ignited Enemies, dealing a portion of that Ignites Damage per second in an area around the enemy. Explosive Shot can no longer Ignite.

Galvanic Shards: Has been renamed to Shockburst Shards. Now causes a pulse of damage when hitting shocked enemies, dealing more Damage and having higher Area of Effect based on the number of fragments that hit. It can no longer Shock or build up Electrocution, and no longer Chains. Is now a Tier 9 Skill (previously Tier 5).

Gas Grenade: Now has a base Radius of 1.8 metres at all gem levels (previously 1.4-2 metres). Now gains additional Cooldown charges as it levels, scaling up to 6 Cooldown charges at gem level 20 (previously 3 at all gem levels). Poison Clouds now expand quicker, and to a larger Area of Effect based on gem level. The Explosion now deals 261-735% Attack Damage at gem levels 5-20 (previously 218-612%), and the Gas Cloud now deals 232-779% Attack Damage (previously 218-612%).

High Velocity Rounds: Riven Armour now has a duration equal to Broken Armour (15 seconds), and refreshes the duration when applied.

Ice Shards: now has a base duration of 10 seconds (previously unlimited duration).

Incendiary Shot: Now has Ignites you inflict with this skill deal Damage 200% more rapidly (previously 200% faster), 30% more Ignite duration for each Fragment in a single Hit (previously increased), and has an Attack Damage of 13-40% at levels 3-20 (previously 11-36%). Now consumes 5 heat (previously 15). 

Mortar Cannon: Now has a Cooldown equal to the Cooldown of the socketed Grenade Skill. Now has a duration of 12 seconds (previously 8), and now has 35% less Life. Now costs 50% less to place, and has 50% less Mana Cost of Supported Grenade Skills. Fixed an issue where Mortar Cannon has a limit of 2 by default, despite stating it was limited to 1.

Plasma Blast: To prevent accidental cancelling, Plasma Blast cannot be cancelled if you were already 90% charged up. It will continue charging until 100% charged and then release the bolt. Now has +2 seconds to Added Attack Time (previously +2 seconds to Total Attack Time). Players using click to move controls can now turn more quickly while channelling.

Siege Ballista: Artillery now deals 54-87% Attack Damage at gem levels 9-20 (previously 44-66%). The Explosion now deals 108-174% Attack Damage at gem levels 9-20 (previously 88-132%). Now has a duration of 12 seconds (previously 8), and now has 35% less Life.

Rapid Shot: No longer overheats, meaning you can keep shooting after you reach maximum heat.

Shockburst Rounds: Has been renamed to Galvanic Rounds. No longer has Cannot Shock. It now emits Chaining Lightning beams when they hit enemies. Now deals 30-190% Attack Damage at gem levels 1-20 (previously 10-36%), and has 400% more chance to Shock. The beams deal the same amount of damage as the projectile, and chain twice. Is now a Tier 5 Skill (previously Tier 11).

Stormblast Bolts: Can now be detonated if they are hit by an arcing shot, such as when chained to from Galvanic Rounds. Explosions now deal 267-632% Attack Damage at gem levels 9-20 (previously 222-470%), and now deal 30% more Damage when detonated by a Detonator. Is now a Tier 11 Skill (previously Tier 9).

Elemental Skill Changes

Infusions generated with Living Bomb, Frost Bomb and Orb of Storms are now automatically collected by the caster, no matter how far away they are.

The following skills have had their Cooldown removed: Flameblast, Eye of Winter, Snap, and Lightning Conduit.

Arc: Now deals 3-59 Lightning Damage at Gem level 5 (previously 2-39), scaling up to 31-585 Lightning damage at Gem level 20 (previously 20-386), and now deals 100% more Damage when Lightning Infused (previously 200%).

Ball Lightning: Now deals 2-35 Lightning Damage at Gem level 11 (previously 2-33), scaling up to 6-119 Lightning Damage at Gem level 20 (previously 6-105). Now has 500% more chance to Shock (previously 375%).

Comet: No longer has +1 second to Total Cast Time. It now has 2.4 seconds Base Cast Time (previously 1 second).

Elemental Weakness: Now has a Duration of 8.4-9 seconds at Gem levels 7-20 (previously 6.4-7.4).

Eye of Winter: Now deals 9-13 Cold Damage at Gem level 13 (previously 16-24), scaling up to 22-32 Cold damage at Gem level 20 (previously 40-59). Now fires 20 Shard Projectiles per second (previously 30), Gains 50% of damage as extra Damage of the corresponding type when passing over an Elemental Ground Effect or Orb (previously 100%), and has a Cast Time of 2 seconds (previously 1.4 seconds). Each use of this Skill deals 400% more damage with its first Hit against each enemy (previously 900%).

Fireball: Now deals 16-24 Fire Damage at Gem level 3 (previously 15-22), scaling up to 266-399 Fire damage at Gem level 20 (previously 224-336).

Firestorm: Now deals 37-56 Fire Damage at Gem level 11 (previously 31-47), scaling up to 133-200 Fire damage at Gem level 20 (previously 111-167). Ice Bolts now deal 32-48 Cold Damage at Gem level 11 (previously 27-40), scaling up to 114-171 Cold damage at Gem level 20 (previously 95-143), and Lightning Bolts now deal 5-101 Lightning Damage at Gem level 11 (previously 4-85), scaling up to 19-361 Lightning damage at Gem level 20 (previously 16-302). Fire Infusion grants 100% more Damage (previously increased Damage).

Frost Wall: Now only has one Cooldown Use (previously 3). Cooldown is now 3 seconds (previously 5 seconds).

Incinerate: Now Deals 39-201.4 Fire Damage per second from Gem levels 9-20 (previously 11.2-57.6)  Now has a 50% movement speed penalty during skill use (previously 70%).

Lightning Conduit: No longer has +1 second to Total Cast Time. Now has 2.4 seconds Cast Time (previously 1 second), and deals 49-146 Lightning Damage at Gem level 13 (previously 69-208), scaling up to 133-398 Lightning damage at Gem level 20 (previously 189-568). Added the Payoff tag, although this does not affect functionality as this skill already could not shock.

Lightning Warp: Debuff Duration is 6 seconds (from 4 seconds).

Living Bomb: The Limit of 1 Active Seed is now per Enemy (previously global).

Orb of Storms: Now offered as a Tier 5 Skill Gem (previously Tier 3).

Snap: Now has a Cast Time of 0.75 seconds (previously 0.5 seconds), and can now Consume Freeze multiple times on Rare and Unique Enemies. Now offered as a Tier 3 Skill Gem (previously Tier 5). No longer has 50% More damage with Hits for Explosions originating from a Unique Enemy.

Spark: Projectiles fired at the same time can Hit the same target no more than once every 1 second (previously 0.66 seconds).

Temporal Chains: Now has a Duration of 8.4-9 seconds at Gem levels 7-20 (previously 6.4-7.4).

Mace Skill Changes

The Attack Speed Penalty has been removed from many Mace Skills, and replaced with Added Attack Time, which scales with Attack Speed. Generally these Skills will be faster with Two-handed Maces, and similar or slightly improved with One-hand Maces.

Many Mace Skills have had their visual effects updated.

Armour Breaker: Now has an Attack Speed of 100% of Base (previously 80%), and now has 0.15 seconds Added Attack Time. Now has 30% more Attack Speed while Dual Wielding (previously 40%), and no longer has +0.2 metres to Melee Strike Range. Quality now grants Breaks 0-20% more Armour (previously 0-20% increased).

Ancestral Warrior Totem: No longer has a Mana cost to place.

Boneshatter: Now grants Endurance Charges when it Stuns Enemies. Stunning Normal and Magic Monsters grants 1 Endurance Charge, Rare Monsters grant 2 Endurance Charges, and Unique Monsters grant 3 Endurance Charges. Quality now provides 20% more Physical Damage at 20% Quality (previously 20% increased Attack Speed). Now has an Attack Speed of 100% of Base (previously 60%), and now has 0.45 seconds Added Attack Time. No longer has +0.2 metres to Melee Strike Range.

Earthquake: No longer has 100% increased magnitude of Jagged Ground it creates. The delay before Earthquake's Jagged Ground erupts is now a detonation time rather than a skill effect duration. Earthquake is no longer restricted from creating Jagged Ground on top of an existing patch. Now has an Attack Speed of 100% of Base (previously 75%), and now has 0.2 seconds Added Attack Time.

Earthshatter: Earthshatter's Spikes have been renamed to Earthen Pillars. Now has a maximum of 6-9 Earthen Pillars at levels 7-20 (previously 6 at all levels), and has a base Duration of 8 seconds (previously 6).Now has an Attack Speed of 100% of Base (previously 80%), and now has 0.1 seconds Added Attack Time. Now has a step forward when attacking, similar to Volcanic Fissure.

Forge Hammer: Now has an Attack Speed of 100% of Base (previously 70%), and now has 0.3 seconds Added Attack Time.

Hammer of the Gods: Hammerfall duration is now unscalable.

Infernal Cry: Combust now deals Attack Damage based on your Weapon Damage, dealing 61-181% Attack Damage at gem levels 3-20 (previously base Fire Attack Damage).

Leap Slam: Now has + 0.65 seconds to Added Attack Time, plus up to 0.5 seconds based on distance travelled (previously Total Attack Time). Now has a minimum use time of 0.65 seconds.

Molten Blast: Now has an Attack Speed of 100% of Base (previously 75%), and now has 0.2 seconds Added Attack Time. Now has Ignite inflicted also Breaks Armour equal to 50% of Ignite Damage

Perfect Strike: Can now be charged while moving.

Shield Wall: Now has a base attack time of 1 second (previously 1.25 seconds).

Shockwave Totem: Mana cost has been reduced by 70%.

Stampede: The windup time before beginning to run has been reduced by approximately 70%. The windup time no longer scales with attack speed, matching the rest of the skill.

Sunder: The animation has been changed to make it much more fluid to use. Now continues its momentum if you were using it while moving. Now has an Attack Speed of 100% of Base (previously 40%), and an Added Attack Time of 0.7 seconds, which scales with Attack Speed.

Supercharged Slam: Can now be charged while moving.

Volcanic Fissure: Now has an Attack Speed of 100% of Base (previously 80%), and now has 0.15 seconds Added Attack Time.

Occult Skill Changes

We were unhappy with Chaos Damage over Time skills such as Essence Drain being outscaled by other options in the late game, despite feeling incredibly powerful early on. We're adjusting the scaling here with the goal of keeping this archetype viable as it moves into higher level content: making it deal slightly less damage in the early campaign but allowing it to scale farther into the endgame. We're also adding new skills and reworked supports, such as Soul Extraction and the udpated Decaying Hex, which can provide even more options for improving endgame damage.

Essence Drain: Damage over time deals 16.5-454.8 Chaos Damage per second from levels 3-20 (previously 19.3-443.5). This continues to scale stronger with higher levels, for example at level 30 it now deals 2368.1 Chaos Damage per second (previously 1955.8).

New Skill: Soul Extraction. Tear the souls of enemies in front of you, dealing Chaos Damage. Removes Decay on the enemy to do massively increased Damage.

New Skill: Soul Rend, available on a new base item Rending Staff. This skill removes Decay on targets to deal massively increased damage similarly to Soul Extraction.

Bind Spectre: The Spirit required to summon spectres has been reduced by up to 35% for monsters with lower life and damage, scaling to no change for monsters with very high life and damage.

Bone Offering: The Explosion now correctly scales with Area modifiers.

Bone Offering: Shielded Minions absorb the first Hit dealing over 5% of their Maximum Life (previously 25%), with the goal of making it much easier to trigger the effect. Shielded Minions also now take 30% less Damage for 1 second after the shield is lost.

Contagion: Now spreads each Poison affecting the killed target to one enemy in range, rather than spreading each of them to all enemies. The poisons will each be spread to a different enemy if possible. Now has Inflicts 1-47 Decay per second at Gem levels 1 to 20.

Enfeeble: Now has a Duration of 8-9 seconds at Gem levels 3-20 (previously 6.2-7.4).

Dark Effigy: Mana cost has been reduced by 70%.

Hexblast: No longer requires half of the curse's duration to have expired to target an enemy, but deals 65% less damage and has 50% less Area of Effect in this case.

Profane Ritual now has inflicts 39-326.1 Decay per second at gem levels 7-20.

Ravenous Swarm: Swarms now attack 40% faster, and no longer expire after a Duration.

Skeletal Arsonist: Minions which explode due to Explosive Demise Command skill's effect are now considered detonators.

Skeletal Brute: Now deals 20% more damage in general, and Command: Shattering Roar now deals 125-187 Cold Damage at Gem level 13 (previously 79-118), scaling up to 326-489 damage at Gem level 20 (previously 188-282). Additionally, its Cooldown is now 3 seconds (previously 8 seconds).

Skeletal Frost Mage: Cooldown on Command: Ice Armour is now 6 seconds (previously 12 seconds), and Ice Armour Duration is now 4 seconds (previously 6 seconds).

Skeletal Snipers: Cooldown on Command: Gas Arrow is now 4 seconds (previously 6 seconds).

Vulnerability: Now has a Duration of 8.4-9 seconds at Gem levels 7-20 (previously 6.4-7.4).

Primal Skill Changes

Cross Slash: now gains more damage from gem levels than previously.

Ferocious Roar: The Armour Break per Empowered Hit has been lowered by roughly 30%.

Flame Breath: Now has a 6 second cooldown (previously 10 seconds). Now has 30% movement speed penalty during use (previously 40%).

Furious Slam: Now gains 20% of damage as extra physical damage at 20% quality (previously 40% increased stun threshold).

Fury of the Mountain: Base Mana cost has been reduced by 25%. Now has the Fire Tag.

Lunar Assault: Now gains 20% of damage as extra cold damage at 20% quality (previously 10%).

Oil Barrage: Empowered Oil Barrage now has You cannot gain Power Charges while using this Skill.

Pounce: Now has 0.35 seconds Added Attack Time (previously 0.2 seconds Total Attack Time). Now has a minimum use time of 0.5 seconds.

Rampage: Now costs 4 rage per second (previously 5). Now deals approximately 6% more damage at all levels. This is a buff.

Rolling Magma: Now has 100% base attack speed (previously 80%). Now has 50% movement speed penalty during use (previously 70%).

Spell Totem: now causes socketed skills to deal 20% more damage per Power Charge consumed (previously 10%).

Thrashing Vines: the interval at which vines lock onto nearby targets now scales with cast speed modifiers.

Thunderstorm: Quality now grants 0-20% more Drenched magnitudes (previously granted 0-5% more Freeze Buildup and 0-10% more chance to be Shocked).

Tornado: Now deals 50% more Physical Damage at all gem levels. Now has Fire, Cold and Lightning tags.

Volcano: Eruption now deals 2-6 Fire Damage at level 1 up to 129-194 Fire Damage at level 20 (previously 121-181 at level 20). Projectiles now deal 3-5 Fire Damage at level 1 up to 99-149 Fire Damage at level 20 (previously 92-138 at level 20). Now gains +1 to limit at gem level 10 and +2 to limit at gem level 20. Can now be retargeted more quickly while channelling.

Wing Blast: Now has 0.3 seconds Added Attack Time (previously 0.3 seconds Total Attack Time). Now deals roughly 10% more damage at all levels.

Spear Skill Changes

Many Spear Skills now have a smaller movement speed penalty during skill use, with the goal of making the weapon feel like a more agile ranged option. Specifically, the following skills now have a 50% movement speed penalty during skill use (previously 70%): Lightning Spear, Twister, Glacial Lance, Explosive Spear, Whirlwind Lance, and Storm Lance.

Blood Hunt: Now has 0.15 seconds Added Attack Time (previously 0.15 seconds Total Attack Time).

Cull the Weak: Now strikes additional targets on successfully culling an enemy.

Disengage: Now has 0.2 seconds Added Attack Time (previously 0.2 seconds Total Attack Time).

Elemental Sundering: Now has Attack Speed is 80% of base (previously 55%). Cold Pulse no longer has 50% More damage for pulses originating from a Unique Enemy.

Explosive Spear: Frenzy Charged variant now deals 200-817% damage at Gem levels 1-20 (previously 200-724%), and has 100% more Ignite Magnitude (previously 100% increased Ignite Magnitude).

Glacial Lance: Explosion now deals 314-755% of Attack damage at Gem levels 7-20 (previously 307—670%).

Rake: No longer has 100% more Magnitude of Bleeding Inflicted. Now has 0.4 seconds Added Attack Time (previously 0.4 seconds Total Attack Time).

Rake: Quality now grants Deals up to an additional 40% more damage, based on the distance travelled (previously 30%).

Spear of Solaris Skill: Now has 1.4 seconds Added Attack Time (previously 1.4 seconds Total Attack Time), and the Pulse now deals 75-122% Attack Damage at Gem levels 13-20 (previously 67-110%).

Storm Lance: Frenzy Charged variant now deals 36-102% Attack Damage at Gem levels 5-20 (previously 36-91%), and the Detonation now deals 189-531% Attack Damage (previously 185-405%).  

Thunderous Leap: Now has 1.1 seconds Added Attack Time (previously 1.1 seconds Total Attack Time). Maximum travel distance reduced by 15%. Now has a minimum  use time of 0.7 seconds.

Twister: Now deals 65-171% Attack Damage at gem levels 1-20 (previously 80-232%).

Twister: Twister's fired at the same time can Hit the same target no more than once every 1 second (previously no more than once every 0.66 seconds).

Whirlwind Lance: Whirlwind now deals projectile damage instead of melee damage.

Wind Serpent's Fury: Serpent now deals 258-398% damage at Gem levels 13-20 (previously 129-199%).

Quarterstaff Skill Changes

Falling Thunder: now gains 30% more damage per power charge at 20% quality (previously 20%).

Flicker Strike: Flickers beyond the first now find targets with 35% reduced distance.

Frozen Locus: Now gains 20% more cold damage at 20% gem quality (previously 20% more Chill magnitude).

Glacial Cascade: Final Burst now has Consumes Freeze on enemies to deal 250% more Damage at Level 1 up to 345% at level 20 (previously 250% more Damage against Non-Unique Enemies and 425% more Damage against Unique Enemies at all levels). Now has 80% base attack speed (previously 75%). Now gains 20% of damage as extra cold damage at 20% quality (previously 15%).

Hand of Chayula: Now has an Attack Speed of 100% of Base (previously 89%), and an Added Attack Time of 0.5 seconds (previously 0.35 seconds Total Attack Time).

Gathering Storm: Now has 0.8 seconds Added Attack Time (previously 0.8 seconds Total Attack Time).

Killing Palm: Now has Dashes and Strikes 2-4 additional valid targets at gem levels 1-20. Previously this unintentionally had no limit resulting in scenarios where additional dashes would uncontrollably hit a large number of enemies.

Mantra of Destruction: Is now considered a Spell.

Siphoning Strike: Shock consumption damage now scales more with gem levels. Quality now grants 30% more stun buildup at 20% quality (previously 50% chance to Daze).

Tempest Flurry: the third and fourth strikes now deal 15% more damage at all levels.

Vaulting Impact: Now has 1 second Added Attack Time (previously 1 second Total Attack Time). Broken Stance now stores 20% of the hit's physical damage (previously 10%).

Wave of Frost: Damage increased by 12% at all gem levels.

Whirling Assault: Now has 1.5 seconds added attack time (previously 1 second total attack time). Quality now grants 30% more Stun Buildup (previously 20% increased Attack Speed). No longer gains more Area of Effect per Level.

Wind Blast: Now deals 10% more damage at all gem levels.

Kalguuran Skill Changes

Grim Pillars: Eruption now deals 74 to 111 Cold damage at level 20 (previously 99 to 149 at level 20), and the Explosion now deals 128 to 191 Cold damage at level 20 (previously 159 to 239 at level 20). Now has a Cast Time of 1.00 second (previously 0.70 seconds), and now creates 5 Grim Pillars at all levels (previously 8).

Leylines: Now grants Deal 10-29% more Damage while on a Leyline at gem levels 1-20 (previously just Spell Damage).

Refutation: Can no longer be obtained.

Remnants of Kalguur: Now has 50% chance to spawn a Remnant on Immobilising an Enemy (previously only when you Stunned an Enemy). The Quality benefit from Gemling Legionnaire's Advanced Thaumaturgy also now applies correctly.

Repulsion: Runic Ward Cost has been reduced by approximately 66%, and now has a Runic Ward cost per Explosion. Now has a Duration of 8-9 seconds at Gem levels 3-20 (previously 6.2-7.4).

Skyfall: No longer has +1 second to Total Cast Time. It now has 2.4 seconds Base Cast Time (previously 1 second).

Spirit Skill Changes

Banner Skills no longer have a shared global limit and are now limited to 1 per type of Banner. They now require 100 Glory to use (previously 200), and Banners now generate half as much Glory per Hit. Banners Skills now have a 10 second duration at all gem levels (previously 6-9.8 seconds at levels 4-20), and the Banner Aura radius is now 4.5-6.1 metres at gem levels 4-20 (previously 6 metres at all gem levels). Banner Skills now generate 50% less Glory from attacking Unique Monsters.

Alchemist's Boon: Is now a Tier 4 Persistent Buff Gem (previously Tier 14). It now Grants 0.40-0.67 Flask Charges Gained Per Second at levels 4-20 (previously 0.22–0.23). Quality now provides +0.10 Flask Charges Gained per second at 20% (previously +0.03).

Arctic Armour: No longer deals Cold Damage per Stage. Now deals 164 to 246 Cold Damage at gem level 20 (previously 101 to 152 per Stage), has 300% more Magnitude of Chill Inflicted (previously 100%), and 200% more Freeze Buildup (previously 100%).

Barkskin: Quality now grants additional Armour equal to 15% of Energy Shield lost at 20% quality (previously 5%).

Cast on Critical: Removed a hidden multiplier resulting in more energy generated than intended.

Cast on Elemental Ailment: Gaining Energy from Igniting is now correctly modified by the percentage of the enemy's Ailment Threshold the Ignite will deal. The result of this change is that modifying your ignite duration and magnitude will now generate more energy.

Charge Regulation: Now grants 27-30% increased Critical Hit Chance while you have a Power Charge at gem levels 14-20 (previously 24-26% more Critical Hit Chance while you have a Power Charge). It now also grants 18-19% increased Skill Speed while you have a Frenzy Charge at gem levels 14-20 (previously 24-25%).

Convalescence: No longer available on the Witch page of the Spirit gemcutting menu.

Herald of Ash: Now ignites as though dealing 30-49% of overkill Damage as Fire Damage at gem levels 4-20, rather than igniting for 17.67-23% of overkill damage as fire damage per second. This does not affect the basic functionality of the skill, but fixes a number of bugs that caused its ignites to not function properly.

Magma Barrier: Now states that Modifiers to Cooldown Recovery Rate also apply to Imbuement Time, this is a descriptional change only. The charge time is now a cooldown modifiable repeat interval. Now becomes fully Imbued after 4 seconds (previously 8).

Herald of Blood: No longer destroys the corpses of enemies it causes to explode. Now grants 10-29% increased Magnitude of Bleeding you Inflict at gem levels 4-20, and no longer grants 43-59% Chance to Aggravate Bleeding.

Herald of Plague: now spreads all regular poison on the target killed instead of only the strongest poison, but spreads each poison to a single enemy, prioritising different enemies if possible.

Mirage Archer: Has been renamed to Projected Mirage. Now has 20% Increased Reservation Efficiency (previously 40%).                                                                                        

Plague Bearer: Now stores Poison over time based on the magnitudes of the Poisons you have inflicted which are affecting their targets. Damage dealt by Plague Bearer is now unscalable, since it is calculated from the Damage of Poisons, which has already been scaled once. Now stores 6% of Expected Poison Damage (previously 4%), up to 296-22886 at gem levels 4-20 (previously 197-15257). Now inflicts Necrotic Poison.

Overwhelming Presence: Now causes Enemies in your Presence to have 18-24% less Elemental Ailment Threshold at gem levels 8-20 (previously reduced Elemental Ailment Threshold), and 19-25% less Stun Threshold (previously reduced Stun Threshold).

Raging Spirits: Now available on the Witch page of the Spirit gemcutting menu instead of the Sorceress page.

Trail of Caltrops: Now creates 3 Caltrops when you Dodge or Use a Travel Skill (previously only when you Dodged)

Wind Dancer: the Gale Force triggered attack no longer deals melee damage, regardless of the type of weapon you have equipped.

Item Skill Changes

Galvanic Field: The Orb duration is now 8 seconds (previously 6).

Parry: Now scales with levels, and deals 65-171% damage at Gem levels 1-20 (previously 65% at all levels).

Parry: Now gains Added Physical Damage based on Equipped Shield's Armour and Evasion Rating (previously was based only on Evasion Rating).

Sigil of Power: Now lists its Limit, which could previously be increased but was not described.

Support Gem Changes

New Lineage Support: Darktongue's Reproach.

New Lineage Support: Greatwolf's Bane.

New Lineage Support: Hyrri's Draw.

New Lineage Support: Innocence's Ambition.

New Lineage Support: Lundara's Gale.

New Lineage Support: Meginord's Pride.

New Lineage Support: Ngamahu's Fire.

New Lineage Support: Sevira's Devotion.

New Lineage Support: Sevira's Malice.

New Lineage Support: Silas' Hunger.

New Lineage Support: Solerai's Spite.

New Lineage Support: Viridi's Lead.

New Support: Abundant Remnants I.

New Support: Abundant Remnants II.

New Support: Amplification.

New Support: Ancestral Advantage.

New Support: Ancestral Inferno.

New Support: Armour Implosion.

New Support: Atmospheric Mana.

New Support: Beguiling Shades.

New Support: Blade Eruption.

New Support: Blood Reave.

New Support: Bloodthirst.

New Support: Breaking Pin.

New Support: Cleaving Stance.

New Support: Cold Inhibitor.

New Support: Combustion.

New Support: Conceal.

New Support: Decay.

New Support: Defensive Stance.

New Support: Dismember I.

New Support: Dismember II.

New Support: Durability II.

New Support: Elemental Penetration.

New Support: Eroding Sands.

New Support: Escalating Totems.

New Support: Excision.

New Support: Explosive Retreat.

New Support: Fire Inhibitor.

New Support: Font of Anger.

New Support: From the Icy Brink.

New Support: Galvanising Blades I.

New Support: Galvanising Blades II.

New Support: Glorious Carnage.

New Support: Gouge.

New Support: Grounding Rod.

New Support: Growing Storm.

New Support: Imminent Doom.

New Support: Impaling Blade I.

New Support: Impaling Blade II.

New Support: Impaling Blade III.

New Support: Infernal Empowerment.

New Support: Infusion Inhibitor.

New Support: Lightning Inhibitor.

New Support: Lunar Bombardment.

New Support: Multitrap.

New Support: Open Wound.

New Support: Open Wound II.

New Support: Overchannel.

New Support: Overpowering Fury.

New Support: Pinned.

New Support: Planned Fuse.

New Support: Prolonged Electrocution.

New Support: Puppet Master I.

New Support: Puppet Master II.

New Support: Quench.

New Support: Reprieve.

New Support: Resilient Shades I.

New Support: Resilient Shades II.

New Support: Sandstorm.

New Support: Searing Flame III.

New Support: Sharpened Blades.

New Support: Shattering Parry.

New Support: Sitting Duck.

New Support: Skitterbots.

New Support: Spectral Staggershot.

New Support: Spectral Twinshot.

New Support: Splintering Ice.

New Support: Unstable Ground.

New Support: Vampirism.

New Support: Volatile Shades.

New Support: Wind Blades.

Support Gem Effects with a trigger that dealt Attack or Spell Damage are now able to be socketed into Spells and Attacks to deal Spell or Attack Damage, matching the skill it is supporting. This change affects the following existing Support Gems: Accelerated Growth, Accelerated Growth II, Catalysing Elements, Electromagnetism, Fan the Flames I, Fan the Flames II, Mana Flare, Living Lightning I, Living Lightning II, and Static Shocks.

Support gems no longer assume that attacks hit enemies, meaning that attacks that do not hit (currently Hollow Form and throwing a Trap) will no longer be supported by many support gems. These gems will still support skills socketed into Hollow Form or the Trap's triggered skill if possible. The main effect of this change is to prevent misleading socketing of support gems that cannot support the damaging skill, which could previously be socketed into Hollow Form despite having no useful effect. Many support gems that support attacks have had their descriptions adjusted to reflect this change.

A number of Support Gems that required you to Shock an enemy now also function when Electrocuting an enemy. This includes Coursing Current, Electromagnetism, Thrill of the Kill and Static Shocks.

Updated the descriptions of Innervate, Bone Shrapnel and Frozen Spite to clarify that they require Killing Blows. This is not a functional change.

Accelerated Growth I: The triggered explosion now deals 3 to 5 Physical Damage at level 1, scaling up to 150 to 225 at level 20 (previously 4 to 6, scaling up to 111 to 167).

Accelerated Growth II: Has been renamed to Malignant Growth. The triggered explosion no longer Blind Enemies on hit, now has an explosion radius of 2.5 metres (previously 1.8 metres), and the explosion now occurs after 3 seconds (previously 1.2). It now deals 5 to 7 Physical Damage at level 1, scaling up to 225 to 338 at level 20 (previously 4 to 6, scaling up to 111 to 167).

Acrimony: Now has a Cost Multiplier of 120% (previously 110%). It now grants Enemies affected by non-Ailment Damage over time from Supported Skills have 100% reduced Life regeneration rate (previously 50%), and Supported Skills deal 20% more non-Ailment Damage over Time.

Admixture: Can no longer be obtained.

Adhesive Grenades I: No longer has Supported Grenade Skills deal 10% Less Damage.

Adhesive Grenades II: Now additionally grants Grenades fired by Supported Skills deal 10% more Damage for each Second they've been stationary, up to a maximum of 40%.

Ailith's Chimes: Now grants a Power Charge when expending Combo (previously 25% Surpassing Chance per Combo expended).

Alignment I, II, and III: Can no longer be obtained.

Amanamu's Tithe: No longer has a 50% chance to grant an Abyssal Modifier when a minion from supported skills dies. Now instead grants an Abyssal Modifier for 20 seconds when you cull and enemy with supported skills. Maximum 1 Abyssal Monster Modifier Gained this Way (previously 3). Now requires level 65 (previously 25).

Ambush Support: Has been renamed to Find Weakness. No longer grants Supported Skill has 100% more Critical Hit Chance against Enemies that are on Full Life. It now has Supported Skill inflicts 5 Critical Weakness on Hit against Enemies on Full Life.

Ammo Conservation III: Has been renamed to Measured Ammo Conservation, and now grants Bolts Fired by Supported Crossbow Attacks have 35% chance to not expend Ammunition (previously 25%).

Arbiter's Reach: Now grants Allies in your Presence gain Guard equal to 10% of your Maximum Life for 6 Seconds (previously 4), every 6 Seconds while a Supported Skill is Active.

Armour Break I, II, III: Can no longer be obtained. Existing gems now grant the same benefit as Break Endurance, and now have the same family as Break Endurance.

Armour Demolish I and II: Now Supports Skills that hit.

Arcane Surge: Now grants you Arcane Surge after spending 40% of your maximum Mana on Supported Skills (previously 100% of your maximum Mana). It also now grants you Arcane Surge for the default duration of 8 seconds (previously 10).

Armour Explosion: Now deals 75-365% Attack Damage at levels 1-20, copying its parent Gem level (previously 30% of default Attack Damage), and now has an Explosion radius of 1.6 metres (previously 1.4).

Astral Projection: No longer has Supported Skills have 25% Less Area of Effect.

Atziri's Allure: No longer has Supported Skills have 20% Less Curse Effect.

Battershout: Now also has a flat Physical Damage component that scales with the level of the socketed Skill gem, dealing 215 to 322 Physical Damage at level 20. Now has a Critical Hit Chance of 5% (previously none).

Barbs III: Can no longer be obtained.

Behead I: Now grants Killing Blows from Supported Strike Skills against Rare Monsters grant one of their Modifiers for 30 seconds (previously 20).

Bhatair's Vengeance: Can now support Skills you use or Trigger yourself (previously only those you use yourself).

Bidding III: Has been renamed to Master's Will.

Biting Frost I: No longer has Supported Skills deal 20% more damage to Frozen Unique Enemies.

Biting Frost II: No longer has Supported Skills deal 20% more damage to Frozen Unique Enemies.

Bleed I, II, III, and IV: Can no longer be obtained.

Blind I: Has been renamed to Surprise Attack, and now grants Supported Skills Blind full life Enemies on Hit (previously Supported Skills Blind Enemies on Hit).

Blind II: Has been renamed to Blinding Potency. It no longer has Supported Skills Blind Enemies on Hit, and now has Blind inflicted with Supported Skills has 40% Increased Effect (previously 20%).

Blindside: Can no longer be obtained.

Bounty: Has been reworked, it now grants Gain 5 Life Flask, Mana Flask and Charm Charges when you kill an enemy with Supported Skills, and Gain 10 Life Flask, Mana Flask and Charm Charges 4 seconds after you kill an enemy with Supported Skills.

Bounty II: Can no longer be obtained.

Brambleslam: The Triggered Skill no longer has Attack Damage of this skill is 35% of Default Attack Damage, instead now scaling with the level of the Supported Skill, dealing 50-109% Weapon Damage at level 20.

Branching Fissures: Can no longer be obtained.

Break Endurance: Has been re-enabled. It now grants 10% Surpassing Chance to gain an Endurance Charge per Power of enemies Fully Armour Broken by Supported Skills.

Break Posture: Can once again be obtained.

Brittle Armour: Now also has Fully Broken Armour you inflict with Supported Skill also increases Cold Damage Taken from Hits.

Brutality I: Now grants Gain 25% of Damage as Extra Physical Damage, and Deal 50% less Elemental Damage (previously Deal 25% More Physical Damage, Deal no Elemental Damage, and Deal no Chaos Damage).

Brutality II: Now grants Gain 30% of Damage as Extra Physical Damage, and Deal 50% less Elemental Damage (previously Deal 30% More Physical Damage, Deal no Elemental Damage, and Deal no Chaos Damage).

Brutality III: Has been renamed to Pure Brutality. It no longer grants Hits with Supported Skills have 20% chance to ignore Enemy Physical Damage reduction.

Brutus' Brain: Can no longer be obtained.

Caltrops: The Triggered Skill no longer has Attack Damage of this skill is 75% of Default Attack Damage, instead now scaling with the level of the Supported Skill, dealing 75-234% of Weapon Damage at level 20.

Catalysing Elements: Triggered skill now has a cooldown of 0.5 seconds at all levels (previously 1 second),  and now deals 25% more damage at level 1 and has greater damage growth at subsequent levels.

Catha's Brilliance: Can no longer be obtained.

Catharsis: Can no longer be obtained, existing versions of this gem will be deleted upon logging in.

Chain I, Chain II and Chain III: The Damage penalty now does not apply to the first hit, only the chains.

Chaos Attunement: No longer grants Supported Skills deal 50% less non-Chaos Damage. It now grants Supported Skills Gain 20% of Damage as extra Chaos Damage (previously 25%).

Cold Exposure: Now grants Supported Skills inflict Exposure for 8 seconds on inflicting Freeze (previously on Critical Hit with Cold Damage).

Cold Penetration: Can no longer be obtained, existing items have been converted into the new Elemental Penetration Support.

Combo Finisher I: Now grants Supported Skills lose Combo if they generate no Combo for 6 seconds (previously 4), Supported Skills deal 40% More Damage (previously 25%), and Supported Skills Require 6 Combo to use (previously 3).

Combo Finisher II: Now grants Supported Skills deal 50% More Damage (previously 40%), and Supported Skills Require 8 Combo to use (previously 5).

Commiserate: Can no longer be obtained.

Controlled Destruction: Now grants Supported Spells deal 30% More Hit Damage (previously 25%).

Cooldown Recovery I: Now grants Supported Skills have 30% Increased Cooldown Recovery rate (previously 25%).

Cooldown Recovery II: Now grants Supported Skills have 40% Increased Cooldown Recovery rate (previously 30%).

Corrosion: Now Breaks Armour equal to 30% of Poison Damage (previously 80%).

Corrupting Cry: Has been reworked to function with the new Corrupted Blood mechanics. It now Inflicts 21-1033 Corrupted Blood (scaling with parent gem level). It now also has Inflicts 50% more Corrupted Blood on Unique enemies.

Crackling Barrier: Can no longer be obtained.

Crater: The Triggered Skill no longer has Attack Damage of this skill is 35% of Default Attack Damage, instead now scaling with the level of the Supported Skill, dealing 50-109% Weapon Damage at level 20. Fissures now last for 10 seconds (previously 6).

Crazed Minions: Now grants Supported Minions deal 40% More Damage if they have revived Recently (previously 30%), and now has a Cost Multiplier of 100% (previously 115%).

Creeping Chill: Now deals Cold damage per second based on the level of the supported skill, dealing 9.7-469.6 Cold Damage per second at gem levels 1-20.

Crescendo II: Now grants Attacks with Supported Skills that are not Final Strikes have 25% increased Attack Speed (previously 15% more Attack Speed).

Crescendo III: Has been renamed to Ancestral Crescendo.

Culmination I and II: Now Support Skills you use yourself.

Deadly Resolve: Now has 90-438% Attack Damage at gem levels 1-20 (previously 90-367%).

Decaying Hex: Profane Decay now instead applies a non-damaging Debuff that inflicts Decay over Time (previously dealt Chaos Damage over Time).

Delayed Reaction: Now grants Hazards with no duration a Base Duration of 2 seconds.

Derange: No longer has Supported Skills gain an Energy Shield cost equal to your Intelligence, or Supported Skills deal 8% more non-Ailment Damage over time per 100 Intelligence. It now has Supported Skills Gain 100% of Mana Cost as Extra Energy Shield Cost, and Supported Skills deal 30% more non-Ailment Damage over time. It can now also support Channelled Skills.

Double Barrel I and II: Now have a Cost Multiplier of 100% (previously 110%).

Double Barrel III: Now has a Cost Multiplier of 100% (previously 110%). No longer has Supported Skills Reload automatically when Heavy Stunning an Enemy with them, or Supported Skills have 20% Less Reload Speed.

Dreamer's Knell: The Triggered Skill no longer has Attack Damage of this skill is 40% of Default Attack Damage, instead now scaling with the level of the Supported Skill, dealing 40-125% of Weapon Damage at level 20.

Electrocute: No longer has Supported Skills cannot inflict Shock.

Elemental Armament III: Has been reworked, and renamed to Elemental Conflux. It now grants Supported Skills 20% deal more Elemental Attack damage, Cannot inflict Elemental Ailments, and Deal 5% more Attack Damage for each Elemental Ailment on Enemies they Hit.

Elemental Discharge: No longer deals Damage based off a percentage of your Intelligence, it now has Spell Damage scaling based on the level of the gem it supports.

Embitter: Now has a Cost Multiplier of 100% (previously 120%).

Empowered Sparks I: Has been renamed to Charged Sparks. Generating a Power Charge with Supported Skills now provides a buff that causes your next 3 Spell casts to Trigger Charged Sparks (previously Empowered 3 Attacks). It can no longer consume Cold-Infusions to Infuse Charged Sparks.

Empowered Sparks II: Has been renamed to Polar Sparks, and been reworked. Generating a Power Charge with Supported Skills now provides a buff that causes your next 3 Spell casts to Trigger Polar Sparks.

Encroaching Ground support now grants 10% more radius per second up to a maximum of 50% (previously 20% increased area of effect up to a maximum of 100%).

Enduring Impact I: Has been reworked, it now grants +10% Surpassing Chance to gain an Endurance Charge per enemy Power on Heavily Stunning with Supported Skills.

Enduring Impact II: Has been reworked, it now grants +15% Surpassing Chance to gain an Endurance Charge per enemy Power on Heavily Stunning with Supported Skills.

Eonyr's Thunder: The triggered Explosion Voltaic Fulmination no longer has a cooldown, and no longer scales with the level of the parent gem. It now also mentions that it cannot Contribute to Electrocution Buildup, as this was previously not explicitly described. Now deals Lightning Damage equal to 15% of Corpse's Maximum Life (previously 5-14%), and has an Explosion radius of 2 metres (previously 1.5-2.1).

Eternal Flame I: No longer has 25% less Flammability Magnitude. It now has 75% increased duration of Ignites on Enemies (previously 100%).

Eternal Flame III: Has been renamed to Inferno, and no longer shares the same Support gem category as Eternal Flame.

Excise: Can no longer be obtained.

Execrate: Can no longer be obtained.

Expanse: Now has Supported Skills have 100% increased Area of Effect (previously 50%). Additionally it now has the Increased Area of Effect Support Family. Existing characters may need to adjust their Support Gems if another Support in the Increased Area of Effect Family is socketed, due to it being an invalid Support Gem combination as result of this change.

Exploit Weakness: Now has a Cost Multiplier of 120% (previously 130%).

Fan the Flames: Now has 10 cooldown charges (previously 5), and gains a cooldown charge every 0.2 seconds (previously 0.5).

Feeding Frenzy II: Now grants Minions from Supported Skills deal 35% more Damage (previously 30%), and Minions from Supported Skills take 30% more Damage (previously 15%).

Fire Penetration: Can no longer be obtained, existing items have been converted into the new Elemental Penetration Support.

Fire Penetration II: Can no longer be obtained.

Fist of War III: Now grants Attacks with Supported Skill are Ancestrally Boosted, no more than once every 10 seconds (previously 14).

Fortress II: No longer has Supported Skills have 20% Less Area of Effect.

Frenzied Riposte: Now has Supported Skills cannot apply Parried.

Fresh Clip I: Has been renamed to Fresh Clip. It now grants Supported Crossbow Skills deal 1% more Damage for each bolt Reloaded by that skill in the past 8 seconds (previously 6 seconds).

Fresh Clip II: Has been renamed to Rapid Clip. It now grants Supported Crossbow Skills deal 2% more Damage for each bolt Reloaded by that skill in the past 4 seconds (previously Supported Crossbow Skills deal 1% more Damage for each bolt Reloaded by that skill in the past 8 seconds).

Frostfire: Now consumes all Freeze consumptions on the enemy to deal 25% more Ignite Damage, plus 25% more Ignite Damage per Freeze consumption consumed.

Frozen Spite: Can now Support any Skill that Hits Enemies, instead of only Attacks.

Gambleshot: No longer has Projectiles from Supported Skills deal 15% Less Damage, and now has a 120% Cost Multiplier (previously 100%).

Garukhan's Resolve: Is now in the Combo Finisher Family. It now requires 12 Combo to use Supported Skills.

Haemocrystals: No longer causes Supported Skills to consume Bleeding, and Triggers the Skill which creates the crystals when hitting a bleeding enemy instead. Is now considered a Fragment Skill and triggered Haemocrystals now behave as a Fragment. Now have a base radius of 1.5 metres (previously 1.0).

Harmonic Remnants I: Now grants Remnants created by Supported Skills can be collected from 40% further away (previously 35%).

Harmonic Remnants II: Now grants Remnants created by Supported Skills can be collected from 60% further away (previously 35%), and no longer grants 20% chance for Supported Skills to create an additional Remnant.

Heightened Charges: Now grants Benefits from Consuming Charges for Supported Skill have 25% Chance to be doubled (previously 20%).

Heightened Curse: Is now a Tier 5 Support Gem.

Hexbloom: Is now a Tier 2 Support Gem.

Holy Descent: Now grants Supported Skills create Consecrated Ground for 8 seconds on landing (previously 4).

Ice Bite I: Can now support Skills you use or Trigger yourself (previously only those you use yourself). Now has gain 25% of Damage as Cold Damage for 6 seconds on Freezing an Enemy with Supported Skills (previously 5 seconds), and now has 50% more Buff duration when Freezing a Unique Enemy.

Ice Bite II: Can now support Skills you use or Trigger yourself (previously only those you use yourself). Now has 50% more Buff duration when Freezing a Unique Enemy.

Ignite I: Now grants Supported Skills have 30% more Flammability Magnitude (previously 100%), and Ignites from Supported Skills deal Damage 20% faster.

Ignite II: Now grants Supported Skills have 40% more Flammability Magnitude (previously 150%), and Ignites from Supported Skills deal Damage 25% faster.

Ignite III: Now grants Supported Skills have 50% more Flammability Magnitude (previously 200%), and Ignites from Supported Skills deal Damage 30% faster (previously 15%).

Impending Doom: Now grants Trigger Doom Blast when targets Cursed by Supported Skills are killed, instead of Trigger Doom Blast when Curses from Supported Skills expire.

Incision: Can no longer be obtained.

Inexorable Critical I: Can no longer be obtained.

Inexorable Critical II: Can no longer be obtained.

Inhibitor: Has been reworked, and has been renamed to Charge Inhibitor. It now Supports any Skill you use or Trigger yourself, causing them to deal more Damage if you have a Charge, but prevents them from consuming Charges.

Innervate: Now has Gain 25% of Damage as Lightning Damage for 5 seconds when shocking or electrocuting an enemy with Supported Skills, instead of when killing a shocked enemy.

Jagged Ground I: Now has a Base Duration of 8 seconds (previously 4 seconds).

Jagged Ground II: Has been renamed to Tectonic Ground.

Lighting Penetration: Can no longer be obtained, existing items have been converted into the new Elemental Penetration Support.

Long Fuse I and II: No longer has the condition that Grenades from Supported Skills cannot explode before the end of their Detonation Time. This means you can detonate them early for bonus damage.

Mana Flare: Now only supports Skills you use yourself.

Mark for Death: Now grants Enemies you Mark with Supported Skills take 30% increased Armour Break (previously Hits against targets Marked by Supported Skills Break Armour equal to 10% of Physical damage dealt).

Mark for Death II: Now grants Enemies you Mark with Supported Skills take 40% increased Armour Break (previously Hits against targets Marked by Supported Skills Break Armour equal to 15% of Physical damage dealt).

Medved's Felling: Has been reworked, it now grants Supported Skills gain Medved's Felling if able to pay the cost of 1% of maximum Life per 5 Rage. Medved's Felling grants Supported Skills 20% of maximum Rage on Melee hit, and 5% increased Attack Speed per 5 Rage.

Morgana's Tempest: No longer has Supported Skills have 35% less Damage.

Muster: No longer grants Supported Minions deal 7% more Damage for each different type of Reviving Minion you have summoned. It instead now grants Supported Undead Minions deal 7% more Damage for each different type of Undead Reviving Minion you have summoned.

Mysticism I: Has been reworked, it now grants You have Mysticism while on full Energy Shield while a Supported Skill is active. Mysticism is a buff that grants 15% more Spell Damage and Mana costs are Converted to Energy Shield costs.

Mysticism II: Has been reworked, it now grants You have Mysticism while on full Energy Shield while a Supported Skill is active, and 35% increased effect of Mysticism while a Supported Skill is active.

Nova Projectiles II: Has been renamed Burst Nova, and now adds a 4 second cooldown (previously 8).

Olroth's Conviction: Now has Supported Skills Cost +500 Runic Ward, instead of Supported Skills Gain 100% of Life and Mana Cost as Extra Runic Ward Cost.

Overcharge: Has been renamed to Overamplification.

Overreach: Can no longer be obtained.

Perfection: The Perfection buff now stacks up to 3 times (previously 4), granting 8% more Damage per stack (previously 5%).

Persistent Ground I: Is now a Tier 3 Support (previously Tier 2).

Persistent Ground II: Is now a Tier 5 Support (previously Tier 3).

Persistent Ground III: Can no longer be obtained.

Pin I: Has been renamed to Pin.

Pin II: Can no longer be obtained.

Pin III: Can no longer be obtained.

Pinpoint Critical: Can no longer be obtained.

Poison I, II, and III: Can no longer be obtained.

Poison Spores: The Pustule Explosion now Deals 38-110% Attack Damage at gem levels 1-20 (previously 38-119%). Now has a Cooldown of 1 second (previously 0.1 second). The Pustule Explosion has been changed to allow for smoother progression when gaining gem levels. Previously the per level poison damage required for the pustules to detonate faster could result in players forgoing levelling up their Poison Spores support as pustules would take too long to Detonate. While this can still occur this has been significantly improved.

Potent Exposure: Now grants 30% increased Effect of Exposure (previously 20%).

Practical Magic I: Now grants Gain 15% more Spell damage for 8 seconds on Heavy Stunning an enemy with Supported Skills (previously increased spell damage).

Practical Magic II: Can no longer be obtained.

Practiced Combo: Now grants 50% chance to build an additional Combo on hit (previously 40%).

Profanity II: Has been renamed to Pervasive Profanity.

Projectile Acceleration I: No longer grants Supported Skills have 40% more Projectile Speed. It instead now grants Supported Skills have 40% increased Projectile Speed.

Projectile Acceleration II: Has been renamed to Phasing. It no longer grants Supported Skills have 40% more Projectile Speed, or Projectiles from Supported Skills have 40% chance to Pierce an Enemy. It instead now grants Supported Skills have 40% increased Projectile Speed, and Projectiles from Supported Skills cannot collide with enemies within 6 metres.

Projectile Acceleration III: Can no longer be obtained.

Projectile Deceleration I: Has been renamed Heavy Projectiles I, and now additionally grants Projectiles from Supported Skills deal 10% more Damage.

Projectile Deceleration II: Has been renamed Heavy Projectiles II, and now additionally grants Projectiles from Supported Skills deal 15% more Damage.

Punch Through: Now applies Easy Target at a magnitude of 15% (previously 3% per metre of Expected Knockback Distance).

Pursuit III: Now grants Supported Skills deal 35% more Melee Damage if you have Damaged an Enemy with a Projectile Attack Hit Recently. It no longer grants Supported Skills deal 30% more Melee Damage if you have Damaged an Enemy with a Projectile Attack Hit in the last two seconds.

Raging Cry: Is now part of the Enraged Warcry family.

Rakiata's Flow: Now only Supports empowered Spells or Attacks (previously Supported any Skill that hit).

Rapid Attacks II: Now grants 20% increased Attack Speed (previously 25%).

Rapid Attacks III: Can no longer be obtained.

Rapid Attacks III: Has been renamed to Frantic Rapid Attacks.

Ratha's Assault: Is no longer in the Rapid Attacks Category, which will allow it to be paired with Rapid Attacks Support Gems. No longer grants 10% increased Attack Speed.

Rearm I: Now a Tier 1 Support Gem (previously Tier 3). Now grants 25% Surpassing Chance for Hazards to rearm after they are triggered (previously 20% chance).

Rearm II: Now grants 35% Surpassing Chance for Hazards to rearm after they are triggered (previously 30% chance).

Refraction III: Has been renamed to Subjugation. It now provides Enemies within radius of Supported Banners have 2% Elemental Exposure per 1000 player Armour, up to a maximum of 50%. It no longer provides Supported Banners apply Refractive Dissolution to Enemies in their radius, or Refractive Dissolution applies 2% Elemental Exposure per 1000 player Armour, up to 80%. The maximum Elemental Exposure applied has been reduced but otherwise functions the same.

Reinforced Totems I and II: Can no longer be obtained.

Remnant Potency I: Now grants 25% increased Remnant Effect (previously 20%), and is now a Tier 3 Support (previously Tier 2).

Remnant Potency II: Has been renamed to Remnant Resonance Support. Now has 40% increased Remnant Effect occurring after 5 seconds (previously 30% after 4 seconds), and is now a Tier 5 Support (previously Tier 3).

Remnant Potency III: Can no longer be obtained.

Rending Apex: Can no longer be obtained.

Retaliate I: Has been reworked and now grants Supported Skills deal 35% more Attack Damage while you have Stun Buildup (previously Supported Skills deal up to 40% more Attack Damage, scaling up as your Stun Bar increases).

Retaliate II: Has been reworked and now grants Supported Skills deal 40% more Attack Damage while you have Stun Buildup (previously Supported Skills deal up to 40% more Attack Damage, scaling up as your Stun Bar increases).

Retreat III: Now provides Supported Skills deal 35% more Projectile Damage if you have Damaged an Enemy with a Melee Hit Recently (previously Supported Skills deal 30% more Projectile Damage if you have Damaged an Enemy with a Melee Hit in the last two seconds).

Ricochet I: Now grants Projectiles from Supported Skills have 75% chance to Chain an additional time from terrain (previously 40%), and now has a Cost Multiplier of 120% (previously 100%).

Ricochet II: Now grants Projectiles from Supported Skills have 100% chance to Chain an additional time from terrain (previously 50%), and now has a Cost Multiplier of 120% (previously 100%).

Rip: Now grants Remnants created this way increased Life Regeneration rate by 10% for 8 seconds when collected, up to a maximum of 100% (previously 5 seconds).

Rising Tempest: Now states Supported Skills deal 12% more Elemental Damage for each Elemental Type of Skills used in the past 8 seconds, rather than Supported Skills deal 12% more Elemental Damage for each Skill used Recently of a different Elemental type. The underlying functionality has not changed, but now tracks skill uses for twice as long.

Searing Flame I: Now provides Supported Skills deal 10% less Damage with Hits (previously 25%), and 50% more Magnitude of Ignite inflicted with Supported Skills (previously 75% more).

Searing Flame II: Now provides Supported Skills deal 20% less Damage with Hits (previously 30%), and 75% more Magnitude of Ignite inflicted with Supported Skills (previously 100% more).

Second Wind I, II, and III: Now specifies it Supports non-instant Skills you use yourself, instead of stating it cannot Support Meta, instant, or Triggered Skills, or Skills used by Minions. This is purely a description change.

Selfless Remnants: Is now a Tier 5 Support (previously Tier 2).

Spectral Volley: No longer has Supported Skills deal 60% less Damage when not fired from Spectral Projectiles, and now has Supported Skills deal 20% less Damage when fired from Spectral Projectiles (previously 20% more).

Splinter Totem I: No longer has Totems created by Supported Skills have 10% less Skill Speed for each time they have splintered, or Totems created by Supported Skills have 20% less maximum Life for each time they have splintered.

Splinter Totem II: No longer has Totems created by Supported Skills have 7% less Skill Speed for each time they have splintered, or Totems created by Supported Skills have 15% less maximum Life for each time they have splintered.

Skittering Stone I: Skittering Stone Minions now have a duration of 20 seconds (previously 10). Each Earthen Formation created by Supported Skills now Triggers Skittering Stones when shattered (previously after killing 5 Enemies). The Minion behaviour has been improved, allowing them to aggro onto enemies more consistently.

Skittering Stone II: Each Earthen Formation created by Supported Skills now Triggers Skittering Stones when shattered (previously after killing 5 Enemies), and Skittering Stone now creates 1 Skittering Stone (previously 2). The Minion behaviour has been improved, allowing them to aggro onto enemies more consistently.

Stoicism I: Now grants 4% more Damage every second (previously 1%).

Stoicism II: Now grants 5% more Damage every second (previously 2%).

Stomping Ground: Triggered Shockwaves no longer have Attack Damage of this skill is 50% of Default Attack Damage. It now instead scales with the level of the parent gem, dealing Weapon Damage of 50-156% at levels  1-20.

Stormfire: Now grants Ignite on Targets Shocked by Supported Skills deals 25% of Fire Damage as Additional Lightning Damage (previously 20%).

Streamlined Rounds: Now grants 50% less Damage (previously 60%), and 30% less Reload Speed (previously 50%).

Stun III: Has been renamed to Relentless Stun.

Styrn's Mountain: Now grants 25% More Stun Threshold for Heavy Stuns while using Supported skills (previously 50%).

Supercritical: Now grants Supported Skills have 75% Increased Critical Damage Bonus (previously 100%).

Swift Affliction I and II: Now grant 30% more Damaging Ailment magnitude in addition to their other effects.

Swift Affliction III: Has been renamed to Acute Affliction.

Syzygy: Can no longer be obtained.

Tasalio's Rhythm: Supported Skills now deal 15% more Damage for each stack of Tasalio's Rhythm (previously 10%), and have a 50% shorter Perfect Timing window for each stack of Tasalio's Rhythm (previously 30%). Now stacks up to 3 times (previously 5).

Tectonic Slams: Now grants 35% Less damage with Aftershocks (previously 45%).

Thrill of the Kill: Has been renamed to Thrill of the Kill I, and now grants Gain 25% of Damage as Lightning Damage (previously only for Attacks).

Thrill of the Kill II: Now grants Gain 25% of Damage as Lightning Damage (previously only for Attacks).

Tireless: Now supports Skills which Empower a specific number of other Skill uses (previously only Warcries).

Uhtred's Constellation: Can no longer Support Triggered Gems. Now has a cost multiplier of 150% (previously 100%).

Uhtred's Rite: Now grants Supported Skills 20% more Damage if you've used a Life Flask in the past 8 seconds (previously during flask effect), and 20% increased Mana Cost Efficiency if you've used a Mana Flask in the past 8 seconds (previously during Flask Effect).

Upheaval II: Has been renamed to Seismic Upheaval.

Upwelling I and II: Can no longer be obtained.

Urgent Totems III: Can no longer be obtained.

Uul Netol's Embrace: Now Breaks Armour equal to 5% of Chaos Damage dealt by Supported Skills (previously 20%).

Vanguard I: Now scales with the level of the parent gem. It now grants 10-66 Guard when you Stun an enemy (previously 2 per 10 Strength), and 10-200 Guard when heavy Stunning (previously 4 per 10 Strength).

Vanguard II: Now scales with the level of the parent gem. It now grants 10-66 Guard when you Stun an enemy (previously 2 per 10 Strength), and 15-300 Guard when heavy Stunning (previously 6 per 10 Strength).

Volatility: Can no longer be obtained, and existing items will be deleted upon logging in.

Volcanic Eruption: The Triggered Skill no longer has Attack Damage of this skill is 20% of Default Attack Damage, instead now scaling with the level of the Supported Skill, dealing 20-62% of Weapon Damage at level 20.

Volt: Now grants 4 Voltaic Charge per meter Travelled up to a maximum of 40 (previously 2, up to a maximum of 30), and now additionally grants 1 Chain per 40 Voltaic Charge.

Vorana's Siege: Now grants 25% More Damage with Hits against Isolated targets (previously 20%).

Wardbound Minions: No longer has the Repeatable tag, and now has the Cold tag.

Window of Opportunity II: Now grants 45% more damage when released with Perfect Timing (previously 35%), and no longer grants Deflection Rating equal to 15% of Evasion Rating for 8 seconds.

Withering Touch: No longer has Supported Skills deal 25% less Damage.

Xibaqua's Rending: Explosion deals base Fire Damage equal to 10% of the Corpse's Maximum Life (previously 6%), and now has a radius of 2 metres (previously 1.5)

