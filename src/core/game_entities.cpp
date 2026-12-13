#include "core/game.hpp"

#include <cmath>
#include <numbers>
#include <optional>

#include "core/bow.hpp"
#include "core/game_local.hpp"
#include "entity/arrow_mesh.hpp"
#include "entity/blob_shadow.hpp"
#include "entity/breath_cloud.hpp"
#include "entity/item_light.hpp"
#include "entity/item_model_mesh.hpp"
#include "entity/mob_mesh.hpp"
#include "entity/mob_swing.hpp"
#include "entity/pickup_magnet.hpp"
#include "entity/wool_drops.hpp"
#include "world/noise.hpp"

namespace mc {

namespace {

// Mobs (Phase 20) and arrows (Phase 21) — every MOVING entity — simulate
// on the SAME fixed per-frame step: a moving body's position at frame N
// must be a pure function of N (the day cycle and the item animation set
// the precedent — real dt varies with load, and a moving body's final
// position would drift by sub-pixels between runs). At the 60 FPS cap the
// real-time speed is exact; at lower caps the body slows down with the
// frame clock (the day cycle's behavior).
constexpr double kMobStepPerFrame = 1.0 / 60.0;

// Arrows share the moving-entity convention (Phase 21).
constexpr double kProjectileStepPerFrame = 1.0 / 60.0;

// Arrow pickup (Phase 42): a STUCK arrow within this radius of the
// player's bottom-center returns to the inventory as the launcher's ammo
// item (Minecraft: walk up to a stuck arrow to pick it up; flying arrows
// are not pickable).
constexpr float kArrowPickupRadius = 1.0f;

// A dropped item is picked up when its bottom-center is within this
// distance of the player's bottom-center (and past the item's pickup
// delay). Minecraft pulls items in gradually (magnetism); the fixed
// radius is the v1 — see docs/KNOWN_ISSUES.md.
constexpr float kPickupDistance = 1.0f;

// Dropped-item animation (Phase 10): derived from the frame counter, not
// the wall clock, so headless runs stay byte-reproducible. At 60 FPS the
// pickup bobs with a 1.5 s period (amplitude 0.05 blocks) and spins once
// every 4 s, like Minecraft's item pickup.
constexpr int kItemBobPeriodFrames = 90;

constexpr int kItemSpinPeriodFrames = 240;

constexpr float kItemBobAmplitude = 0.05f;

} // namespace

void Game::updateEntities(double dt) {
    // V3-1 Phase B (D3): the ACTIVE dimension's entity list + mob system
    // (the player's dimension ticks; the other dimension's entities
    // FREEZE — no tick, the references stay valid, the design's ruling).
    // In the overworld (the default) these aliases are the pre-Phase-B
    // ents / m_mobs — the bit-identical red line.
    std::vector<std::unique_ptr<Entity>>& ents = currentEntities();
    // V3-10a: the three-way (the End's empty pool fast-exits — the 10c slot, the Phase B structural no-op shape).
    MobSystem& mobs = playerInNether() ? m_nether.mobs
        : playerInEnd() ? m_end.mobs : m_mobs;
    // Mob spawning (Phase 20): a deterministic frame cadence from the data
    // config (first_spawn_frame keeps the 60-frame no-input baseline
    // mob-free). The scan is a pure function of world + player, so the
    // same runs spawn the same mobs.
    // The cadence is the data base scaled by the difficulty (Phase 25:
    // check_every_frames / hostileSpawnRateScale — 30 -> 60/30/20 for
    // easy/normal/hard). Normal = the base itself (baseline unchanged).
    // V3-1 Phase B / V3-3: the nether's pool fast-exits while its
    // spawn list is empty (the structural no-op — the Phase B "Phase C
    // fills it" slot; V3-3 fills it from data/mob_spawning_nether.json
    // at init, so an in-session run with the nether built spawns from
    // the nether pool, the overworld's from the overworld's — the
    // dimension gate above). The belt over the data: the empty-config
    // check keeps a stripped asset set from picking a no-type pool.
    if (mobs.mobsEnabled && !mobs.spawnConfig.mobs.empty() &&
        m_frameCount >= mobs.spawnConfig.firstSpawnFrame &&
        m_frameCount %
                checkEveryFramesFor(mobs.spawnConfig.checkEveryFrames,
                                    mobs.difficulty) ==
            0) {
        attemptMobSpawn();
    }
    // The mobs need the player's state for their AI (the player updates
    // before the entities in the frame; a dead player is not chased).
    // Mobs step on the fixed kMobStepPerFrame (see its comment); the other
    // entities keep the real dt (they rest — a dropped item's position is
    // an exact boundary regardless of the dt history).
    const Vec3 playerPos = m_player->position();
    const bool playerAlive = !m_player->isDead();
    // V3-10c: the EYE-CONTACT pass (the FIXED slot — before the mob
    // loop, the setPlayer feed's position twin: the geometry reads the
    // frame-fresh player aim, and the mobs' update below then runs
    // with the provocation's current truth). Per mob with a data
    // eye_contact_range > 0 (the flag gate — a range-0 mob is the bit
    // root): the aim ray (eye origin, the UX-8g convention) hits the
    // mob's FULL AABB (the head-only read's documented relaxation —
    // the 2.9 box's head is its top ~0.5) inside the data range AND
    // unoccluded by the aim block (the t_block > t_mob strict
    // ordering — the transparent-block occlusion's MC read, the
    // raycast's own semantics). ZERO stream draws (pure geometry +
    // the mob's integer frame counter — the ambient roll's contrast,
    // the determinism's clean side: a no-input run's aim is the saved
    // view, byte-identical across runs).
    // V3-12b: the ×N form (every player's gaze can provoke — solo:
    // one player = the original primary's geometry, bit-identical;
    // the aim gate: solo the camera path, net the first-person form).
    for (std::size_t pi = 0; pi < m_players.size(); ++pi) {
        const Player& p = *m_players[pi];
        if (p.isDead()) {
            continue;
        }
        const Vec3 eye = p.eyePosition();
        const Vec3 aim = (m_players.size() == 1) ? aimForward()
                                                 : playerAimForwardFor(p);
        const std::optional<BlockHit> aimBlock =
            (m_players.size() == 1) ? targetBlock() : targetBlockFor(p);
        const float tBlock = aimBlock ? aimBlock->distance : 1e30f;
        for (auto& entity : ents) {
            auto* mob = dynamic_cast<MobEntity*>(entity.get());
            if (mob == nullptr || mob->dead()) {
                continue;
            }
            const float range = mob->def().properties.eyeContactRange;
            if (range <= 0.0f) {
                continue; // no eye contact (the bit root)
            }
            const float tMob =
                raycastAabb(eye, aim, mob->aabbMin(), mob->aabbMax());
            const bool looking =
                tMob >= 0.0f && tMob < std::min(range, tBlock);
            if (mob->eyeContactFeed(looking)) {
                MC_LOG_DEBUG("eye contact provoked '" + mob->def().name +
                             "' at (" + std::to_string(mob->position().x) +
                             ", " + std::to_string(mob->position().y) +
                             ", " + std::to_string(mob->position().z) +
                             ") f" + std::to_string(m_frameCount));
            }
        }
    }
    // Arrow pre-step positions (Phase 21): captured before the update so
    // the swept arrow-vs-mob hit test below can run over each arrow's
    // per-step displacement.
    std::vector<std::pair<Projectile*, Vec3>> arrowSteps;
    for (auto& entity : ents) {
        if (auto* arrow = dynamic_cast<Projectile*>(entity.get())) {
            arrowSteps.push_back({arrow, arrow->position()});
        }
    }
    // Phase 73: INDEX loop (not range-for): the skeleton's shoot
    // callback (invoked inside mob->update) pushes a new arrow into
    // ents — a vector reallocation would DANGLE the range-for's
    // reference (latent P27 UB, exposed the first time a skeleton
    // finally got an unobstructed line of sight). The index re-fetches
    // ents[i] from the current storage every iteration, so the
    // deferred arrow is reached and takes its spawn-frame step — the
    // original intent. (No pass ERASES from ents mid-loop, so the
    // index is stable enough; removals run in the post-loop despawn
    // pass.)
    for (std::size_t i = 0; i < ents.size(); ++i) {
        auto& entity = ents[i];
        if (auto* mob = dynamic_cast<MobEntity*>(entity.get())) {
            mob->setPlayer(playerPos, playerAlive);
            // V2-4: the weather feed (the setPlayer pattern) — rain
            // extinguishes the burning mob the way water does (the
            // inWater ∨ raining extension in the mob's fire section;
            // off/clear = false = the pre-V2-4 water-only semantics).
            mob->setRaining(m_weather.raining);
            mob->update(kMobStepPerFrame);
            // SURV-5: the mob's active status effects tick on the SAME
            // fixed mob step (frame-locked, hard rule 8) — the damage
            // floors use the effect's min_health_mob (poison: 0, the mob
            // can die; a killing tick flows through the existing
            // despawn/drop path below). count == 0 fast-exits (every
            // effect-free mob's frame is bit-identical to before).
            mob->updateStatusEffects(kMobStepPerFrame, m_effects);
        } else if (dynamic_cast<Projectile*>(entity.get()) != nullptr) {
            // Moving entity: the fixed step (kProjectileStepPerFrame).
            entity->update(kProjectileStepPerFrame);
        } else {
            entity->update(dt);
        }
    }
    // V3-10c: the CARRY pass (the 10c-lite block steal — the FIXED slot
    // after the mob loop: the mobs' positions this frame are the scan's
    // truth, and the setBlock writes run in the update's main-thread-
    // writer window, the journal's single choke point). Per
    // carries_blocks mob (the data flag gate — the bit root otherwise):
    //   PICKUP (uncarried, EVERY frame — the Minecraft 1/20-tick read at
    //   the 60 fps step): the 4x3x4 region around the feet (x/z ±2,
    //   y 0..2), the x→y→z deterministic order (the scanExplosion's
    //   scan-order precedent — the recon's R6: an un-pinned order is an
    //   un-pickable cell) — the first non-air ∧ carriable (the block's
    //   data predicate) ∧ stateless (the register-time belt — a stateful
    //   carriable cannot exist, the defensive read) with an unoccluded
    //   line from the mob's eye (the hasLineOfSight's aim-occlusion
    //   twin — the eye sees the block) is picked up.
    //   PLACE (carried, once every kCarryPlaceFrames — the MC 1/2000-
    //   tick read at 60 fps = 6000 frames ~ 100 s; the frame-mod's
    //   zero-stream discipline over a per-frame probability: the shared
    //   global cadence is deterministic and the deviation is recorded):
    //   the 2x2x2 region around the feet (x/z ±1, y 0..1), the same
    //   order — the first AIR cell with a SOLID floor beneath (the
    //   block rests on something) and no player-box intersection (the
    //   mob never places on the player) is placed.
    //   The Minecraft "flat-floor exemption" (never steal a block whose
    //   floor is a full flat field) is REMOVED — the recon's ruling:
    //   the End is all flat endstone, the rule would make the feature
    //   inert, and the hollowing IS the experience goal (deviation).
    {
        // the pass itself runs every frame (the pickup's cadence — the
        // frame-mod gates only the PLACE branch below).
        World& world = currentWorld();
        for (auto& entity : ents) {
            auto* mob = dynamic_cast<MobEntity*>(entity.get());
            if (mob == nullptr || mob->dead() || !mob->carriesBlocks()) {
                continue;
            }
            const Vec3 pos = mob->position();
            const int fx = static_cast<int>(std::floor(pos.x));
            const int fy = static_cast<int>(std::floor(pos.y));
            const int fz = static_cast<int>(std::floor(pos.z));
            if (!mob->carried().valid()) {
                // The pickup (the every-frame attempt). The 4x3x4 band
                // is the GROUND + the two levels up (dy -1..1 from the
                // feet's cell: the enderman stands ON the block it
                // steals — the plateau's endstone is one below the feet,
                // the void-air band above is the chorus's level): a
                // 0..2-from-feet band would scan the air over a
                // standing mob and the feature would be inert (the
                // probe's first catch).
                bool picked = false;
                for (int dx = -2; dx <= 2 && !picked; ++dx) {
                    for (int dy = -1; dy <= 1 && !picked; ++dy) {
                        for (int dz = -2; dz <= 2 && !picked; ++dz) {
                            const int cx = fx + dx;
                            const int cy = fy + dy;
                            const int cz = fz + dz;
                            const BlockID id = world.getBlock(cx, cy, cz);
                            if (id == BlockID::air()) {
                                continue;
                            }
                            const Block& b = m_blocks.at(id);
                            if (!b.properties.carriable || b.hasState()) {
                                continue; // not a carry target (the belt)
                            }
                            // The eye's line (the §3 aim-occlusion's
                            // twin — the mob "sees" the block the way
                            // the player aims it: the FIRST non-air
                            // cell of the eye->center ray is the
                            // target itself = seen; a nearer non-air
                            // cell = occluded. (hasLineOfSight would
                            // reject the target's own cell — the
                            // arrow-impact read, the probe's second
                            // catch.)
                            const Vec3 from = mob->eyePosition();
                            const Vec3 to {static_cast<float>(cx) + 0.5f,
                                           static_cast<float>(cy) + 0.5f,
                                           static_cast<float>(cz) + 0.5f};
                            const float reach = length(to - from);
                            if (reach > 1e-4f) {
                                const Vec3 dir = (to - from) / reach;
                                const std::optional<BlockHit> hit =
                                    raycastBlock(world, m_blocks, from, dir,
                                                 reach);
                                if (hit &&
                                    (hit->block.x != cx ||
                                     hit->block.y != cy ||
                                     hit->block.z != cz)) {
                                    continue; // a nearer block occludes
                                }
                            }
                            // The steal (the choke point — the journal /
                            // the light / the mesh ride along, the
                            // V3-14a explodeAt's write precedent).
                            setBlock(cx, cy, cz, BlockID::air());
                            mob->setCarried(id);
                            MC_LOG_DEBUG("carried '" + b.name + "' at (" +
                                         std::to_string(cx) + ", " +
                                         std::to_string(cy) + ", " +
                                         std::to_string(cz) + ") f" +
                                         std::to_string(m_frameCount));
                            picked = true;
                        }
                    }
                }
            } else if (m_frameCount % kCarryPlaceFrames == 0) {
                // The place (the cadence-gated branch).
                const BlockID carried = mob->carried();
                bool placed = false;
                for (int dx = -1; dx <= 1 && !placed; ++dx) {
                    for (int dy = 0; dy <= 1 && !placed; ++dy) {
                        for (int dz = -1; dz <= 1 && !placed; ++dz) {
                            const int cx = fx + dx;
                            const int cy = fy + dy;
                            const int cz = fz + dz;
                            if (world.getBlock(cx, cy, cz) !=
                                BlockID::air()) {
                                continue;
                            }
                            // The floor (the block rests on a solid —
                            // the end's plateau / the base-rock ocean's
                            // top, the MC's "on the ground" read).
                            if (!m_blocks.at(world.getBlock(cx, cy - 1, cz))
                                     .properties.solid) {
                                continue;
                            }
                            // The player's box (the strict cell-AABB
                            // overlap — the mob never places ON any
                            // player, the knockback-less belt).
                            // V3-12b: the ×N check (every player's box —
                            // solo: one player, the bit-identical test).
                            const bool overlapsPlayer =
                                [this, &cx, &cy, &cz]() {
                                for (std::size_t pi = 0;
                                     pi < m_players.size(); ++pi) {
                                    const Vec3 pmin =
                                        m_players[pi]->aabbMin();
                                    const Vec3 pmax =
                                        m_players[pi]->aabbMax();
                                    if (pmin.x < cx + 1 && pmax.x > cx &&
                                        pmin.y < cy + 1 && pmax.y > cy &&
                                        pmin.z < cz + 1 && pmax.z > cz) {
                                        return true;
                                    }
                                }
                                return false;
                            }();
                            if (overlapsPlayer) {
                                continue;
                            }
                            setBlock(cx, cy, cz, carried);
                            mob->setCarried(BlockID::invalid());
                            MC_LOG_DEBUG("placed '" +
                                         m_blocks.at(carried).name +
                                         "' at (" + std::to_string(cx) +
                                         ", " + std::to_string(cy) + ", " +
                                         std::to_string(cz) + ") f" +
                                         std::to_string(m_frameCount));
                            placed = true;
                        }
                    }
                }
            }
        }
    }
    // Arrow hits (Phase 21): a swept test from each arrow's pre-step
    // position to its new one against every live mob's AABB — raycastAabb
    // with the per-step displacement as the direction, where t in [0, 1]
    // is a hit inside this step (t = 0: the arrow starts inside the mob).
    // The first mob hit (entity index order) takes the launcher's data
    // damage + the charge-scaled knockback along the arrow's horizontal
    // velocity (Phase 42, core/bow.hpp arrowKnockback), and the arrow is
    // consumed (the despawn pass removes it this frame). Arrows fly
    // through the player and every other entity
    // (collidesWithEntities = false) and never damage the player
    // (single-player v1, docs/KNOWN_ISSUES.md).
    for (auto& [arrow, prev] : arrowSteps) {
        if (arrow->dead()) {
            continue;  // a mob hit this step already consumed it
        }
        // V3-10d: the crystal's SHATTER-ON-ARROW sweep (the data gate's
        // arrow twin — the non-solid crystal's physics never collides
        // the arrow, so the swept segment tests the 6 fixed crystal
        // slots' AABBs: a hit shatters the crystal (the shatter's
        // single choke point — the break + the blast + the self-harm)
        // and CONSUMES the arrow (the MC arrow-vs-crystal-entity read;
        // the player's own bow is the crystal's only ranged killer). A
        // no-crystal / no-arrow frame runs zero tests (the structural
        // root — the playerInEnd + ids' validity gate).
        if (playerInEnd() && m_states.endCrystalId.valid() &&
            m_blocks.at(m_states.endCrystalId).properties.shatterOnArrow) {
            const Vec3 step0 = arrow->position() - prev;
            for (const auto& slot : kEndCrystalSlots) {
                const int cx = static_cast<int>(std::floor(slot.x));
                const int cy = static_cast<int>(std::floor(slot.y));
                const int cz = static_cast<int>(std::floor(slot.z));
                if (currentWorld().getBlock(cx, cy, cz) !=
                    m_states.endCrystalId) {
                    continue;
                }
                const float t = raycastAabb(
                    prev, step0,
                    Vec3 {static_cast<float>(cx), static_cast<float>(cy),
                          static_cast<float>(cz)},
                    Vec3 {static_cast<float>(cx) + 1.0f,
                          static_cast<float>(cy) + 1.0f,
                          static_cast<float>(cz) + 1.0f});
                if (t >= 0.0f && t <= 1.0f) {
                    shatterCrystalAt(cx, cy, cz);
                    arrow->kill(); // the shatter's consume
                    break;
                }
            }
            if (arrow->dead()) {
                continue;
            }
        }
        if (arrow->stuck()) {
            // V3-14b: the fireball's impact blast — a stuck fireball
            // explodes where it hit (the arrow's stick-and-age twin
            // replaced by the consume-at-impact; the arrow itself
            // keeps Phase 24's stick, the branch's data gate is the
            // explode flag). The position is the box center (the
            // kSize/2 offset is under the blast's radius noise).
            if (arrow->explodes() && !arrow->dead()) {
                explodeAt(arrow->position(), arrow->explodeRadius(),
                          arrow->explodeSource());
                arrow->kill();
            }
            // V3-10b: the pearl's landing — a stuck pearl teleports the
            // THROWER to the landing point (the fireball's consume-at-
            // impact twin, the zero-damage shape: no blast, no self-
            // hit, the documented deviation) and despawns.
            if (arrow->teleports() && !arrow->dead()) {
                pearlLanding(arrow);
            }
            // V3-10d: the dragon fireball's IMPACT cloud (the
            // pearlLanding's consume-at-impact twin, the zero-damage
            // shape: the impact itself is the cloud's spawn + the
            // projectile's despawn — the cloud is the damage, the
            // D11's read; the arrow / ghast fireball / pearl keep
            // their stuck paths bit-identically, the data gate).
            if (arrow->leavesCloud() && !arrow->dead()) {
                currentEntities().push_back(
                    std::make_unique<BreathCloudEntity>(
                        currentWorld(), m_blocks, arrow->position(),
                        kDragonFireballCloudDuration,
                        kDragonFireballCloudRadius));
                arrow->kill();
            }
            continue;  // stuck in a block (Phase 24): no motion, no hits
        }
        const Vec3 step = arrow->position() - prev;
        // Mob-shot arrows (Phase 27) can hit the player: the same swept
        // test as the mobs, run FIRST (the arrow's target). The player's
        // own bow arrows are unflagged and keep flying through the player
        // (no self-damage). V3-12b: the ×N sweep (any player can be hit —
        // the index order, the first hit consumes the arrow; solo: one
        // player, the bit-identical test).
        if (arrow->hurtPlayer()) {
            bool consumed = false;
            for (std::size_t pi = 0; pi < m_players.size() && !consumed;
                 ++pi) {
                Player& pl = *m_players[pi];
                PlayerSession& ps = *m_sessions[pi];
                if (pl.isDead()) {
                    continue;
                }
                const float tp =
                    raycastAabb(prev, step, pl.aabbMin(), pl.aabbMax());
                if (tp >= 0.0f && tp <= 1.0f) {
                    pl.damage(arrow->damage(), false,
                              {Player::DamageSource::Arrow, {}});
                    if (arrow->effectId() >= 0) {
                        // SURV-5: the arrow's effect lands on the player
                        // (the skeleton's wither) through the SAME single
                        // choke point as the spider's on_hit_effect (the
                        // name is init-cross-checked; the instant
                        // settlement is a no-op for a lingering effect
                        // like the wither).
                        applyPlayerEffectFor(
                            pl, ps, m_effects.at(arrow->effectId()).name,
                            arrow->effectDuration(), arrow->effectTier());
                        syncAbsorptionFor(pl, ps); // the pool takes
                        // the new total
                    }
                    arrow->kill();
                    if (arrow->explodes()) {
                        // V3-14b: the player-contact blast — the
                        // fireball's hurtPlayer flag is the contact
                        // trigger (the direct damage is 0, the blast is
                        // the hit).
                        explodeAt(arrow->position(),
                                  arrow->explodeRadius(),
                                  arrow->explodeSource());
                    }
                    MC_LOG_DEBUG("mob arrow hit player for " +
                                 std::to_string(arrow->damage()));
                    consumed = true;
                }
            }
            if (consumed) {
                continue; // consumed: no mob test this step
            }
        }
        for (auto& entity : ents) {
            auto* mob = dynamic_cast<MobEntity*>(entity.get());
            if (mob == nullptr || mob->dead() || mob == arrow->source()) {
                continue;  // the shooter's own arrow never self-hits
            }
            if (arrow->explodes() || arrow->teleports()) {
                // V3-14b: the fireball passes through mobs (the
                // Minecraft fireball's twin — a mob cannot block the
                // ghast's shot; its block is the terrain's). V3-10b:
                // the pearl's twin (a mob cannot block the throw; the
                // MC's pass-through, the zero-damage shape).
                continue;
            }
            const float t =
                raycastAabb(prev, step, mob->aabbMin(), mob->aabbMax());
            if (t < 0.0f || t > 1.0f) {
                continue;
            }
            if (mob->damage(arrow->damage())) {
                m_sessionStats.mobsKilled += 1; // V3-13: the kill stat (the
                                         // arrow's lethal hit)
            }
            // Phase 42: the knockback scales with the shot's charge
            // (arrowKnockback in core/bow.hpp — a full-power shot
            // reproduces the legacy melee-style constants bit-exactly).
            mob->addKnockback(arrowKnockback(arrow->velocity(),
                                             arrow->power()));
            if (arrow->effectId() >= 0 && !mob->dead()) {
                // SURV-5: the arrow's effect lands on the mob (the poison
                // bow's arrow). applyEffect runs the gates (affects_mobs —
                // init-cross-checked for a bow's arrow — and the undead
                // exemption: a poisoned zombie / skeleton is ignored).
                // A mob KILLED by this arrow's damage takes no effect
                // (it despawns with its drops this frame).
                mob->applyEffect(arrow->effectId(), arrow->effectDuration(),
                                 m_effects, arrow->effectTier());
            }
            m_sound.play("hurt");
            arrow->kill();
            break;
        }
    }
    // Entity-vs-entity separation (Phase 19; the player-vs-item part is
    // the Phase 16 pass, now generalized): the pass runs over a fixed-order
    // body list — the player first (immovable: Minecraft pushes items out
    // of the player), then the entity list by index — so the pair order
    // and the exact-center tie are deterministic (an item dropped exactly
    // at the player's feet goes to the player's -x side, the Phase 16
    // direction). Overlapping pairs are pushed apart along the
    // minimum-penetration axis (50/50 between two pushable bodies, full
    // span against an immovable one); projectiles never participate
    // (collidesWithEntities). Repeated until stable, capped (see
    // separateEntityList).
    std::vector<Entity*> bodies;
    bodies.reserve(ents.size() + 1);
    bodies.push_back(m_player);
    for (auto& entity : ents) {
        bodies.push_back(entity.get());
    }
    separateEntityList(bodies);
    // Item merge: index order, `j` absorbed into `i` (j > i). A removed
    // entity is skipped as a future merge target, so each item is absorbed
    // at most once (deterministic result for a given spawn order).
    const std::size_t n = ents.size();
    std::vector<bool> gone(n, false);
    for (std::size_t i = 0; i < n; ++i) {
        if (gone[i]) {
            continue;
        }
        auto* a = dynamic_cast<ItemEntity*>(ents[i].get());
        if (a == nullptr) {
            continue;
        }
        for (std::size_t j = i + 1; j < n; ++j) {
            if (gone[j]) {
                continue;
            }
            auto* b = dynamic_cast<ItemEntity*>(ents[j].get());
            if (b != nullptr && b->canMergeInto(*a)) {
                a->absorb(*b);
                gone[j] = true;
            }
        }
    }
    // V2-6: the pickup MAGNET — the frame-locked draw-in of READY drops
    // and STUCK arrows toward the player (entity/pickup_magnet.hpp: one
    // fixed displacement per game frame, a pure function of the
    // distance + m_frameCount + the kMobStepPerFrame step — the
    // frame-locked moving-entity class, hard rule 8). It runs after the
    // physics / separation / merge (the final pre-pickup positions) and
    // before the pickup passes below (a drawn-in entity can be
    // collected this frame). Drops are ROOM-CHECKED (hasRoomAt — the
    // magnet never pushes a drop through a block, the MC wall rule; a
    // blocked step leaves the drop where it is, retried next frame);
    // stuck arrows are pulled OUT of their block (that is the pickup's
    // point — no room check: a stuck arrow's AABB is inside solid by
    // construction, and a stuck arrow takes no physics steps). A
    // no-input run has no ready drops and no stuck arrows (zero
    // entities in the 60-frame baseline) = zero motion = the baseline
    // byte-identical (structural immunity).
     // V3-12b: the ×N magnet (each ready drop / orb / stuck arrow is
     // drawn toward the NEAREST player — the pure function with the
     // index tie-break; solo: one player = the original playerPos, the
     // bit-identical displacement).
    const auto nearestPlayerPos = [this](const Vec3& pos) -> const Vec3& {
        float best = 1e30f;
        std::size_t bi = 0;
        for (std::size_t pi = 0; pi < m_players.size(); ++pi) {
            const float d = lengthSq(m_players[pi]->position() - pos);
            if (d < best) {
                best = d;
                bi = pi;
            }
        }
        return m_players[bi]->position();
    };
    for (std::size_t i = 0; i < n; ++i) {
        if (gone[i]) {
            continue;
        }
        auto* item = dynamic_cast<ItemEntity*>(ents[i].get());
        if (item != nullptr) {
            if (!item->pickupReady()) {
                continue;
            }
            const Vec3 disp = pickupMagnetDisplacement(item->position(),
                                                       nearestPlayerPos(
                                                           item->position()),
                                                       m_frameCount,
                                                       kMobStepPerFrame);
            if (disp != Vec3::zero()) {
                const Vec3 next = item->position() + disp;
                if (item->hasRoomAt(next)) {
                    item->setPosition(next);
                }
            }
            continue;
        }
        auto* arrow = dynamic_cast<Projectile*>(ents[i].get());
        if (arrow != nullptr) {
            if (arrow->stuck() && !arrow->ammoItem().empty()) {
                const Vec3 disp =
                    pickupMagnetDisplacement(arrow->position(),
                                             nearestPlayerPos(
                                                 arrow->position()),
                                             m_frameCount, kMobStepPerFrame);
                if (disp != Vec3::zero()) {
                    arrow->setPosition(arrow->position() + disp);
                }
            }
            continue;
        }
        // V2-11 (XP): the READY orbs take the SAME magnet as the ready
        // items (the dynamic_cast branch — the item / arrow paths above
        // are bit-level unchanged): the frame-locked pull + the room
        // check (the magnet never pushes an orb through a block).
        auto* orb = dynamic_cast<ExpOrbEntity*>(ents[i].get());
        if (orb == nullptr || !orb->pickupReady()) {
            continue;
        }
        const Vec3 disp = pickupMagnetDisplacement(
            orb->position(), nearestPlayerPos(orb->position()), m_frameCount,
            kMobStepPerFrame);
        if (disp != Vec3::zero()) {
            const Vec3 next = orb->position() + disp;
            if (orb->hasRoomAt(next)) {
                orb->setPosition(next);
            }
        }
    }
    // Pickup (Phase 11): items within kPickupDistance of a player's
    // bottom-center that are past their pickup delay go into that
    // player's inventory (deterministic entity index order, the players
    // tried in index order — the first with room collects; if none has
    // room the item stays where it is and is retried next frame).
    // V3-12b: the ×N form (solo: one player, the bit-identical pickup;
    // D8: the "pickup" timbre plays for the LOCAL player only).
    const float pickupSq = kPickupDistance * kPickupDistance;
    for (std::size_t i = 0; i < n; ++i) {
        if (gone[i]) {
            continue;
        }
        auto* item = dynamic_cast<ItemEntity*>(ents[i].get());
        if (item == nullptr || !item->pickupReady()) {
            continue;
        }
        // Validity is guaranteed: drops are validated at init and only
        // spawn from that validated data.
        const ItemID iid = m_items.idForName(item->itemName());
        for (std::size_t pi = 0; pi < m_players.size(); ++pi) {
            const Vec3 d = item->position() - m_players[pi]->position();
            if (lengthSq(d) > pickupSq) {
                continue;
            }
            // SURV-3: the picked-up stack's damage returns with it;
            // V2-12 (format 27): its enchantments too (the
            // Inventory::add merge rule: same-item AND same-damage AND
            // same-enchants only).
            if (m_sessions[pi]->inventory.add(
                    iid, item->count(), m_items, item->damage(),
                    item->enchants()) < 0) {
                continue; // this inventory full: try the next player
            }
            gone[i] = true;
            // CRAFT-3: the generic "pickup" timbre (items have no
            // sound_material — YAGNI, documented), spatialized at the
            // picked item's position.
            if (pi == static_cast<std::size_t>(m_localSlot)) {
                m_sound.play("pickup", item->position());
            }
            // V2-3: the pickup.<item> tutorial event — the PLAYER's
            // pickup of a dropped ItemEntity (the single choke point:
            // the merge / despawn paths above never fire it, mob drops
            // are unrelated), every frame the entity pass runs (hard
            // rule 8). The collector is the actor (the D12's gate).
            emitTutorialEvent("pickup." + item->itemName(), 1,
                              m_players[pi].get());
            break;
        }
    }
    // V2-11 (XP): the orb pickup — the SAME deterministic index order,
    // radius (kPickupDistance, pickupSq above) and pickup delay as the
    // item pickup: a READY orb within a player's radius is collected
    // into that player's experience pool (m_xpTotal += value — the
    // curve derives the level), the orb is removed, and the "pickup"
    // timbre plays (REUSED — the 8-event set, no new wav; spatialized
    // at the orb, the item pattern). The pool is unbounded, so the
    // first in-range player (the index order — the nearest with the
    // tie-break) always collects. V3-12b: the ×N form (solo: one
    // player, the bit-identical pickup).
    for (std::size_t i = 0; i < n; ++i) {
        if (gone[i]) {
            continue;
        }
        auto* orb = dynamic_cast<ExpOrbEntity*>(ents[i].get());
        if (orb == nullptr || !orb->pickupReady()) {
            continue;
        }
        for (std::size_t pi = 0; pi < m_players.size(); ++pi) {
            const Vec3 d = orb->position() - m_players[pi]->position();
            if (lengthSq(d) > pickupSq) {
                continue;
            }
            gone[i] = true;
            m_players[pi]->gainXp(orb->value());
            if (pi == static_cast<std::size_t>(m_localSlot)) {
                m_sound.play("pickup", orb->position());
            }
            break;
        }
    }
    // Arrow pickup (Phase 42): a STUCK arrow within kArrowPickupRadius of
    // a player's bottom-center returns to that player's inventory as the
    // launcher's ammo item (Minecraft: walk up to a stuck arrow to pick
    // it up). Flying arrows are not pickable (they are in the air). Same
    // deterministic index order as the item pickup above; if no player's
    // inventory has room the arrow stays stuck and is retried next frame.
    // V3-12b: the ×N form (solo: one player, the bit-identical pickup).
    {
        const float arrowPickupSq =
            kArrowPickupRadius * kArrowPickupRadius;
        for (std::size_t i = 0; i < n; ++i) {
            if (gone[i]) {
                continue;
            }
            auto* arrow = dynamic_cast<Projectile*>(ents[i].get());
            if (arrow == nullptr || !arrow->stuck() ||
                arrow->ammoItem().empty()) {
                continue;
            }
            // Validity is guaranteed: the ammo item exists (init
            // cross-check, the launcher's 'ammo' field / the mob's
            // 'ammo').
            const ItemID aid = m_items.idForName(arrow->ammoItem());
            for (std::size_t pi = 0; pi < m_players.size(); ++pi) {
                const Vec3 d = arrow->position() - m_players[pi]->position();
                if (lengthSq(d) > arrowPickupSq) {
                    continue;
                }
                if (m_sessions[pi]->inventory.add(aid, 1, m_items) < 0) {
                    continue; // this inventory full: try the next player
                }
                gone[i] = true;
                if (pi == static_cast<std::size_t>(m_localSlot)) {
                    m_sound.play("pickup");
                }
                const Vec3 p = arrow->position();
                MC_LOG_DEBUG("picked up stuck arrow (" +
                             arrow->ammoItem() + ") at (" +
                             std::to_string(p.x) + ", " + std::to_string(p.y) +
                             ", " + std::to_string(p.z) + ")");
                break;
            }
        }
    }
    // Despawn: merged-away / picked-up + aged-out / impact / below the
    // kill plane + dead mobs (Phase 20: their data-defined drops spawn
    // here, AFTER the list rebuild — pushing during the scan would lose
    // them) + mobs beyond the despawn distance from the player.
    const float despawnSq =
        mobs.spawnConfig.despawnDistance * mobs.spawnConfig.despawnDistance;
    struct PendingDrop {
        std::string item;
        int count;
        Vec3 pos;
    };
    std::vector<PendingDrop> mobDrops;
    // V2-11 (XP): the dead mobs' XP orb grants (collected like the drops
    // — the spawn runs AFTER the list rebuild below, the mobDrops twin;
    // one orb per dead mob with a data xp > 0, at the mob's rest
    // position = the drop-point twin).
    struct PendingXp {
        int value;
        Vec3 pos;
    };
    std::vector<PendingXp> mobXpOrbs;
    int mobDeaths = 0;
    for (std::size_t i = 0; i < n; ++i) {
        if (gone[i]) {
            continue;
        }
        MobEntity* mob = dynamic_cast<MobEntity*>(ents[i].get());
        // V3-10d: the BOSS outlives the despawn ring (the dragon's
        // 40-block distance despawn would eat it mid-orbit — the R2's
        // distance exemption; a non-boss mob despawns exactly as
        // before, the bit root).
        if (mob != nullptr && !mob->dead() &&
            !mob->def().properties.boss) {
            // V3-12b: the ×N despawn ring — a mob survives while within
            // the distance of ANY player (the index-order scan, the
            // first in-range keeps it; solo: one player = the original
            // playerPos ring, bit-identical).
            bool far = true;
            for (std::size_t pi = 0; pi < m_players.size() && far; ++pi) {
                if (lengthSq(mob->position() - m_players[pi]->position()) <=
                    despawnSq) {
                    far = false;
                }
            }
            if (far) {
                gone[i] = true;
                continue;
            }
        }
        if (!ents[i]->shouldDespawn()) {
            continue;
        }
        // V3-10d: the ASCENSION delay (the dead boss's corpse stays for
        // the ritual's kDragonAscentTotalFrames — the game pass drives
        // the flight + the bookkeeping; a non-boss dead mob is removed
        // this frame exactly as before, the bit root). The hold covers
        // ascension -1 TOO: a corpse the game pass has not booked yet
        // (the death frame's pass saw the player out of the End, or the
        // spawn-seam's same-frame kill) must survive until the
        // bookkeeping runs — removing it un-booked would lose the
        // defeat marker (no egg) and respawn the boss, the gate-216
        // first-run death loop the re-capture + this hold close).
        if (mob != nullptr && mob->dead() &&
            mob->def().properties.boss &&
            mob->ascensionFrames() < kDragonAscentTotalFrames) {
            continue;
        }
        gone[i] = true;
        // V3-10d: the boss's death bookkeeping is the GAME PASS's
        // (ritual anchor — the stat / the tutorial / the death line /
        // the egg / the XP burst, the R14's 0-frame-gap ruling): the
        // despawn pass NEVER books a boss's death (a boss corpse reaching
        // this point is already booked — the hold above releases it only
        // at ascension kDragonAscentTotalFrames). A non-boss death books
        // here, bit-identically.
        if (mob != nullptr && mob->dead() &&
            !mob->def().properties.boss) {
            // SURV-7: the per-mob kill counter — every DEAD mob, drop-
            // less included (the death is the event, not the drop; a
            // distance despawn does NOT count — the mob was never dead).
            ++m_stats["kill." + mob->def().name];
            // UX-7: the tutorial kill event (the death-REMOVAL point,
            // any cause of death — the same place the drops spawn; the
            // data-driven mob name).
            emitTutorialEvent("kill." + mob->def().name, 1);
            // V3-10c: the death's E2E evidence line (the teleport /
            // provoke / carry DEBUG lines' twin — the death frame + the
            // rest position, the drop point's coordinates): the gate's
            // kill-arm assertion. Every other mob's death logs the same
            // shape (the data-driven name, no species switch).
            const Vec3 dp = mob->position();
            MC_LOG_DEBUG("mob '" + mob->def().name + "' died at (" +
                         std::to_string(dp.x) + ", " + std::to_string(dp.y) +
                         ", " + std::to_string(dp.z) + ") f" +
                         std::to_string(m_frameCount));
        }
        if (mob != nullptr && mob->dead() &&
            !mob->def().properties.drops.empty()) {
            // Every data entry becomes its own item entity (Phase 28: a
            // mob can drop several items, e.g. leather + beef), spawned
            // in list order at the same rest position. Phase 38: a range
            // entry is rolled once with the mob's seeded stream (a
            // deterministic death frame → a reproducible roll); a roll of
            // 0 drops nothing for that entry (the skeleton's 0-2 bones).
            // V2-15: a wool_drops mob's WOOL entry follows the INSTANCE
            // state (the pure woolDeathDropName — the armor / bed
            // pattern): the woolly death drops the instance-color
            // variant (the 1-3 count, the entry's range); the BARE
            // death (a sheared mob) drops NO wool at all — the entry is
            // skipped BEFORE its roll (no stream draw for a drop that
            // cannot happen). Every other entry, and every non-wool
            // mob, is bit-identical to the pre-V2-15 path.
            for (const MobDrop& drop : mob->def().properties.drops) {
                const std::optional<std::string> itemName =
                    woolDeathDropName(mob->def().properties, drop,
                                      mob->isBare(), mob->woolColor());
                if (!itemName) {
                    continue; // the sheared death: the wool entry is
                              // skipped (no roll, no drop)
                }
                const int n = mob->rollDropCount(drop.countMin,
                                                 drop.countMax);
                if (n > 0) {
                    mobDrops.push_back({*itemName, n, mob->position()});
                }
            }
            ++mobDeaths;
        }
        // V2-11 (XP): the dead mob's data `xp` grant (independent of the
        // drops — a drop-less mob with xp > 0 still grants; xp 0 = no
        // orb, the data gate). Collected like the drops: the spawn runs
        // after the list rebuild below, at the same rest position
        // (the drop-point twin).
        if (mob != nullptr && mob->dead() &&
            mob->def().properties.xp > 0) {
            mobXpOrbs.push_back({mob->def().properties.xp, mob->position()});
        }
        // V3-10c: the CARRIED instance's 100% death drop (the Minecraft
        // read — the enderman dies holding its block; the instance
        // state, the wool death drop's twin position: it rides the
        // death pass, not the data drops' list). The item is the
        // block's OWN name (buildBlockItems' 1:1 — every block ships
        // its item, the init's belt; endstone drops endstone, the
        // chorus drops the chorus_plant item, its chance_drops' twin).
        // A mob that died without the carry flag (the bit root) never
        // reaches the valid check.
        if (mob != nullptr && mob->dead() && mob->carried().valid()) {
            mobDrops.push_back({m_blocks.at(mob->carried()).name, 1,
                                mob->position()});
        }
    }
    if (std::none_of(gone.begin(), gone.end(), [](bool g) { return g; })) {
        return;
    }
    std::vector<std::unique_ptr<Entity>> kept;
    kept.reserve(n);
    for (std::size_t i = 0; i < n; ++i) {
        if (!gone[i]) {
            kept.push_back(std::move(ents[i]));
        } else if (auto* mob = dynamic_cast<MobEntity*>(ents[i].get())) {
            // ENT-1: free the mob's dynamic swing mesh (if it ever swung
            // — the key is absent otherwise) so its GL buffers die with
            // the entity. The pointer key is valid here: the pointee is
            // destroyed only AFTER this rebuild (unique_ptr move).
            mobs.swingMeshes.erase(mob);
            // V2-15: the wool variant's per-entity render assets (the
            // same despawn point — the static variant mesh's GL buffers
            // die with the entity, the swingMeshes twin). A non-wool
            // mob never gets a key (structural: the maps stay untouched).
            mobs.woolVariants.erase(mob);
            mobs.woolVariantMeshes.erase(mob);
            // V3-10d: the boss singleton's removal (the ascension's
            // final frame — the m_end.m_dragon raw pointer dies with
            // the entity, the updateDragonGameplay's liveness scan's
            // twin; a non-dragon removal never matches, the bit root).
            if (m_end.m_dragon == mob) {
                m_end.m_dragon = nullptr;
            }
        }
    }
    ents = std::move(kept);
    for (const PendingDrop& drop : mobDrops) {
        // Validity is guaranteed: drops are validated at init. The drop
        // spawns at the mob's bottom-center with zero velocity (the same
        // deterministic rest-position convention as broken blocks).
        const Item& it = m_items.at(m_items.idForName(drop.item));
        ents.push_back(std::make_unique<ItemEntity>(
            currentWorld(), m_blocks, it.name, it.maxStack, drop.count,
            drop.pos));
        // V3-10c: the drop's E2E evidence line (the death / teleport /
        // carry DEBUG lines' twin — the item, the count (a 0-1 rolled
        // drop that came up 0 never reaches this line: the n > 0 gate
        // upstream), and the rest position): the gate's kill-arm
        // assertion. Data-driven (every mob's death drop logs the same
        // shape, no species switch).
        const Vec3 dp = drop.pos;
        MC_LOG_DEBUG("mob drop '" + drop.item + "' x" +
                     std::to_string(drop.count) + " at (" +
                     std::to_string(dp.x) + ", " + std::to_string(dp.y) +
                     ", " + std::to_string(dp.z) + ") f" +
                     std::to_string(m_frameCount));
    }
    // V2-11 (XP): the dead mobs' XP orbs (the single spawn point; the
    // value is data-validated 1..9 at init — the belt clamp in the
    // entity constructor is unreachable here).
    for (const PendingXp& x : mobXpOrbs) {
        spawnExpOrb(x.value, x.pos);
    }
    if (mobDeaths > 0) {
        m_sound.play("death");
    }
}

void Game::spawnExpOrb(int value, Vec3 pos) {
    // V2-11 (XP): one grant = one orb (no merge, no split — the value is
    // 1..9 by the data discipline; the constructor clamps as the belt).
    // value <= 0 spawns nothing: the grant points gate on their data
    // (xp / mine_xp / smelt_xp > 0) and this is the shared choke point's
    // belt.
    if (value <= 0) {
        return;
    }
    currentEntities().push_back(std::make_unique<ExpOrbEntity>(
        currentWorld(), m_blocks, value, pos));
}

void Game::drawItemEntities(const Mat4& view, const Mat4& projection,
                            RenderPass pass) {
    // PRE-6 / LGT-4: dropped items take the light of the cell they sit in
    // (the AABB-center cell, itemDropLight) via the vertex shader's
    // per-draw override (u_useLightOverride / u_lightOverrideSky /
    // u_lightOverrideBlock — the PRE-6 drop names, renamed neutral when
    // the beacon beams joined the pattern) — a stone cube dropped in an
    // unlit cave no longer glows like daylight.
    // render.drop_light (code default true, the render.fog /
    // render.water_ripples getBool precedent — config.json is untouched)
    // gates it: OFF = the three uniforms are NEVER set,
    // u_useLightOverride stays its link-time 0 and the vertex branch never
    // runs, so the pipeline is the v0.29.0 one bit-for-bit (the gate 113
    // S1 off control). The program's uniform state persists per program
    // object across draws (Renderer::draw unbinds after every draw), so
    // each drop draw MUST reset u_useLightOverride = 0 afterwards — a
    // leak would light the next draw (mobs, chunks, arrows) with this
    // drop's cell light.
    const bool dropLightOn = m_config.getBool("render.drop_light", true);
    for (const auto& entity : currentEntities()) {
        const ItemEntity* item =
            dynamic_cast<const ItemEntity*>(entity.get());
        if (item == nullptr) {
            continue;
        }
        const ItemID iid = m_items.idForName(item->itemName());
        if (!iid.valid()) {
            continue; // cannot happen (item data is validated at init)
        }
        const Item& it = m_items.at(iid);
        // CRAFT-2: a model item (a tool / material with a 'model'
        // section) renders its box mesh — replacing the legacy INVISIBLE
        // non-block drop. The box samples the per-item model texture
        // (the icon PNG: it carries transparent pixels, so the model
        // joins the BLENDING pass only — unblended they would draw as an
        // opaque black square, the icon-hand pattern), double-sided
        // (culling OFF for the batch). No model = the legacy paths
        // bit-level unchanged (the block cube below / the invisible
        // non-block drop).
        if (it.model.has_value()) {
            const std::size_t idx = static_cast<std::size_t>(iid.value);
            // PRE-5: the model item routes by its init-time icon census
            // (m_itemCutout) — a PURE cutout icon (alpha set ⊆ {0, 255})
            // draws in the CUTOUT pass (discard + depth write, visible
            // through the leaf holes); an icon with a translucent core
            // stays in the BLEND pass. Never the opaque pass (the icon
            // carries transparent pixels — unblended it would draw as an
            // opaque black square, the CRAFT-2 pattern).
            const RenderPass want =
                (idx < m_itemCutout.size() && m_itemCutout[idx])
                    ? RenderPass::Cutout
                    : RenderPass::Blend;
            if (pass != want) {
                continue;
            }
            if (idx >= m_itemModelTextures.size() ||
                !m_itemModelTextures[idx].valid()) {
                continue; // cannot happen (the texture loads at init)
            }
            const Mesh& mesh = itemModelMesh(iid);
            if (!mesh.valid()) {
                continue;
            }
            // Bob + spin from the frame counter (see kItemBobPeriodFrames):
            // deterministic in headless runs; at 60 FPS the pickup bobs
            // with a 1.5 s period and spins around once every 4 s (the
            // block-cube-drop convention).
            const Vec3 p = item->position();
            const float t = static_cast<float>(m_frameCount);
            const float bob =
                kItemBobAmplitude *
                std::sin(2.0f * std::numbers::pi * t /
                         static_cast<float>(kItemBobPeriodFrames));
            const float spin = 2.0f * std::numbers::pi * t /
                               static_cast<float>(kItemSpinPeriodFrames);
            const Vec3 center {p.x, p.y + item->height() * 0.5f + bob, p.z};
            // The model geometry is canonical unit space (-0.5..0.5); the
            // block cube bakes kSize into its geometry, the model applies
            // it in the matrix — the same world footprint.
            const Mat4 model = Mat4::multiply(
                Mat4::translate(center),
                Mat4::multiply(Mat4::rotateY(spin),
                               Mat4::scale(ItemEntity::kSize)));
            // The program must be BIND first: Renderer::draw unbinds the
            // program after every draw, and a uniform call on an unbound
            // program is GL_INVALID_OPERATION (the residual error then
            // poisons the lazy mesh-upload's glGetError — same pattern as
            // drawArrows).
            m_basicShader.bind();
            m_basicShader.setUniform1i("u_useTexture", 1);
            // PRE-6: this drop's cell light (the vertex override; the
            // reset below restores the 0 every other draw expects).
            if (dropLightOn) {
                const std::pair<float, float> light =
                    itemDropLight(currentWorld(), *item);
                m_basicShader.setUniform1i("u_useLightOverride", 1);
                m_basicShader.setUniform1f("u_lightOverrideSky", light.first);
                m_basicShader.setUniform1f("u_lightOverrideBlock",
                                           light.second);
            }
            m_renderer.setCulling(false); // double-sided box
            m_itemModelTextures[idx].bind();
            m_renderer.draw(mesh, m_basicShader, view, projection, model);
            // PRE-6: the reset (draw unbound the program — re-bind): the
            // override must not leak into the draws that follow.
            if (dropLightOn) {
                m_basicShader.bind();
                m_basicShader.setUniform1i("u_useLightOverride", 0);
            }
            m_atlas.texture().bind(); // restore for the passes that follow
            m_renderer.setCulling(true);
            continue;
        }
        if (it.type != ItemType::Block) {
            // Tools have no in-world cube (the held-item view arrives with
            // the UI in Phase 15).
            continue;
        }
        const Block& block = m_blocks.at(it.block);
        // PRE-5: the block-cube drop routes by the block's properties —
        // opaque blocks stay in the opaque pass, `cutout` blocks (leaves)
        // join the cutout pass, the remaining transparent blocks (glass)
        // the blend pass.
        const RenderPass want =
            !block.properties.transparent
                ? RenderPass::Opaque
                : (block.properties.cutout ? RenderPass::Cutout
                                           : RenderPass::Blend);
        if (pass != want) {
            continue;
        }
        const Mesh& mesh = itemMesh(it.block);
        if (!mesh.valid()) {
            continue;
        }
        // Bob + spin from the frame counter (see kItemBobPeriodFrames):
        // deterministic in headless runs; at 60 FPS the pickup bobs with a
        // 1.5 s period and spins around once every 4 s.
        const Vec3 p = item->position();
        const float t = static_cast<float>(m_frameCount);
        const float bob =
            kItemBobAmplitude *
            std::sin(2.0f * std::numbers::pi * t /
                     static_cast<float>(kItemBobPeriodFrames));
        const float spin = 2.0f * std::numbers::pi * t /
                           static_cast<float>(kItemSpinPeriodFrames);
        const Vec3 center {p.x, p.y + item->height() * 0.5f + bob, p.z};
        const Mat4 model =
            Mat4::multiply(Mat4::translate(center), Mat4::rotateY(spin));
        // PRE-6: the block-cube path needs the program bound before the
        // per-draw uniform (Renderer::draw binds on its own, but the
        // override must be set first — the model path's pattern).
        if (dropLightOn) {
            const std::pair<float, float> light =
                itemDropLight(currentWorld(), *item);
            m_basicShader.bind();
            m_basicShader.setUniform1i("u_useLightOverride", 1);
            m_basicShader.setUniform1f("u_lightOverrideSky", light.first);
            m_basicShader.setUniform1f("u_lightOverrideBlock", light.second);
        }
        m_renderer.draw(mesh, m_basicShader, view, projection, model);
        // PRE-6: the reset (draw unbound the program — re-bind).
        if (dropLightOn) {
            m_basicShader.bind();
            m_basicShader.setUniform1i("u_useLightOverride", 0);
        }
    }
}

const Mesh& Game::itemMesh(BlockID id) {
    auto it = m_itemMeshes.find(id);
    if (it != m_itemMeshes.end()) {
        return it->second;
    }
    Mesh& mesh = m_itemMeshes[id];
    const ItemMeshGeometry geom =
        makeItemCubeGeometry(m_blocks.at(id), m_atlas.layout());
    auto r = mesh.upload(geom.vertices, geom.indices);
    if (!r.ok()) {
        MC_LOG_ERROR("Item mesh build failed for block '" +
                     m_blocks.at(id).name + "': " + r.error().describe());
    }
    return mesh;
}

const Mesh& Game::itemModelMesh(ItemID id) {
    // CRAFT-2: the cached box-model mesh for a model item. Only model
    // items are looked up (the callers gate on item.model / the texture);
    // a non-model id yields the invalid cached mesh (the callers skip
    // invalid). The geometry is static per item (makeItemModelGeometry
    // is a pure function of the parsed data), so build-once + cache is
    // byte-reproducible across runs. The cache is sized at init, before
    // any frame renders.
    const std::size_t idx = static_cast<std::size_t>(id.value);
    assert(idx < m_itemModelMeshes.size());
    Mesh& mesh = m_itemModelMeshes[idx];
    if (!mesh.valid()) {
        const Item& item = m_items.at(id);
        if (item.model.has_value()) {
            // PRE-5: the geometry carries the cutout identity mark (the
            // init-time icon census) on its vertices (location 8).
            const ItemMeshGeometry geom = makeItemModelGeometry(
                item.model.value(),
                idx < m_itemCutout.size() && m_itemCutout[idx]);
            auto r = mesh.upload(geom.vertices, geom.indices);
            if (!r.ok()) {
                MC_LOG_ERROR("Item model mesh build failed for item '" +
                             item.name + "': " + r.error().describe());
            }
        }
    }
    return mesh;
}

void Game::attemptMobSpawn() {
    // V3-1 Phase B: the ACTIVE dimension's mob system / world / entity
    // list (the overworld aliases are the pre-Phase-B m_mobs / world /
    // ents — the bit-identical red line; the nether's empty pool
    // makes this a structural no-op there — Phase C fills it).
    // V3-3: the TYPE TABLE is the game's single registry (m_mobs.
    // mobTypes — the content is dimension-agnostic: one mob's data is
    // the same mob in both dimensions, and the render caches key on
    // THIS table's MobID space). The dimension's MobSystem owns the
    // POOL (spawnConfig / difficulty / spawnCounter / the enable flag)
    // + the live entities — the nether's mobs member therefore never
    // loads a type table (its empty registry is structural: the gate
    // below exits on its pool, not its types).
    // V3-10a: the three-way (the End's empty pool fast-exits — the 10c slot, the Phase B structural no-op shape).
    MobSystem& mobs = playerInNether() ? m_nether.mobs
        : playerInEnd() ? m_end.mobs : m_mobs;
    World& world = currentWorld();
    std::vector<std::unique_ptr<Entity>>& ents = currentEntities();
    // The live-mob census (count + bottom-centers for the clearance rule).
    // V3-10d: the BOSS is exempt (the dragon is a singleton, never counted
    // against the pool cap — the enderman pool's cap-4 must stay free while
    // the boss is alive, the R2's census exemption; a non-boss mob is
    // counted exactly as before, the bit root).
    int mobCount = 0;
    std::vector<Vec3> mobPositions;
    for (const auto& entity : ents) {
        if (const MobEntity* mob =
                dynamic_cast<const MobEntity*>(entity.get())) {
            if (mob->def().properties.boss) {
                continue;
            }
            ++mobCount;
            mobPositions.push_back(entity->position());
        }
    }
    if (mobCount >= mobs.spawnConfig.maxMobs) {
        MC_LOG_DEBUG("mob spawn f" + std::to_string(m_frameCount) +
                     ": cap reached (" + std::to_string(mobCount) +
                     " live), attempt skipped");
        return;
    }
    // Deterministic weighted type pick among the data-listed mobs (the
    // seed mixes the world seed with the frame, so the choice is a pure
    // function of the run). ONE stream value per attempt, reduced into
    // the total-weight domain and walked over the cumulative list (the
    // Phase 39 weights; all weights 1 — the shipped data — is exactly
    // the legacy pick % list.size()). Note: the pick happens BEFORE the
    // light gate, so an attempt whose type cannot spawn at the current
    // light is simply wasted (e.g. a zombie pick by day) — the cadence,
    // not the type, decides when attempts happen.
    const std::uint64_t pick =
        splitmix64(static_cast<std::uint64_t>(currentSeed()) ^
                   (std::uint64_t{0x9E3779B97F4A7C15} *
                    static_cast<std::uint64_t>(m_frameCount)));
    // V3-3: the type resolves in the SHARED registry (m_mobs.mobTypes —
    // see the function head; the overworld's mobs IS m_mobs, so this is
    // the pre-V3-3 expression there, the bit-identical red line).
    const Mob& def = m_mobs.mobTypes.at(m_mobs.mobTypes.idForName(
        mobs.spawnConfig
            .mobs[mobs.spawnConfig.pickIndex(pick %
                                          static_cast<std::uint64_t>(
                                              mobs.spawnConfig.totalWeight()))]
            .id));

    // Player anchor: the player's column + the floor block under its feet
    // (the highest solid cell at or below the feet in that column).
    const Vec3 p = m_player->position();
    const int px = static_cast<int>(std::floor(p.x));
    const int pz = static_cast<int>(std::floor(p.z));
    int floorY = -1;
    for (int y = static_cast<int>(std::floor(p.y)); y >= 0; --y) {
        if (m_blocks.at(world.getBlock(px, y, pz)).properties.solid) {
            floorY = y;
            break;
        }
    }
    if (floorY < 0) {
        return;  // the player is over the void: no spawning
    }
    // Spawn protection (Phase 25): hostiles are gated by the difficulty's
    // radius around the world spawn point; passive mobs pass 0 (exempt).
    const float protection = def.properties.hostile
        ? spawnProtectionRadius(mobs.difficulty)
        : 0.0f;
    auto cell = findMobSpawnCell(world, m_blocks, mobs.spawnConfig.minRadius,
                                 mobs.spawnConfig.maxRadius, px, pz, floorY,
                                 def.model.width, def.model.height,
                                 m_dayCycle.dayFactor(),
                                 def.properties.spawnMaxLight,
                                 m_player->aabbMin(), m_player->aabbMax(),
                                 mobPositions, protection, mobs.spawnPoint.x,
                                 mobs.spawnPoint.z, m_nightSkyLevel,
                                 def.properties.spawnsInAir,
                                 def.properties.walksOnLava);
    if (!cell) {
        MC_LOG_DEBUG("mob spawn f" + std::to_string(m_frameCount) +
                     ": pick '" + def.name + "' found no valid cell "
                     "(light gate / clearance / protection)");
        return;
    }
    // Spawn at the cell center; the floor branch's feet sit on the floor
    // top (cell.y + 1 — V2-17: a stateful slab floor tops out at its solid
    // region, spawnFloorTop, the findMobSpawnCell twin; every other shape
    // keeps the exact legacy cell.y + 1.0), the in-air branch's (V2-14,
    // the bat — the data flag) feet sit at the box floor cell's bottom
    // (cell.y itself — the cell IS the air box, no floor beneath it), and
    // the lava-surface branch's (V3-3, the strider — the data flag) feet
    // sit on the lava's top (cell.y + 1.0 — the cell holds a FLUID, the
    // block there is air, so spawnFloorTop's exact legacy +1.0; the
    // walker's integrate then owns the plane as its floor).
    const float spawnY = def.properties.spawnsInAir
        ? static_cast<float>(cell->y)
        : static_cast<float>(cell->y) +
              spawnFloorTop(world, m_blocks, cell->x, cell->y, cell->z);
    const Vec3 spawn {static_cast<float>(cell->x) + 0.5f, spawnY,
                      static_cast<float>(cell->z) + 0.5f};
    MC_LOG_DEBUG("mob spawn f" + std::to_string(m_frameCount) +
                 ": '" + def.name + "' at (" + std::to_string(spawn.x) +
                 ", " + std::to_string(spawn.y) + ", " +
                 std::to_string(spawn.z) + ")");
    // The per-mob seed is the world seed mixed with the (increasing)
    // spawn counter, so the same runs produce the same mobs with the
    // same AI streams.
    ++mobs.spawnCounter;
    const std::uint64_t seed =
        static_cast<std::uint64_t>(currentSeed()) ^
        (std::uint64_t{0x9E3779B97F4A7C15} * mobs.spawnCounter);
    auto mob = std::make_unique<MobEntity>(world, m_blocks, def, spawn,
                                           seed);
    // Phase 58: the fire system reaches the mobs (Minecraft's lava ignites
    // every entity). Arm from the SAME fire definition + config duration
    // as the player's ignition; an asset set without the fire effect
    // leaves every mob inert (structural, the P57 pattern).
    if (m_fireEffectId != -1) {
        const Effect& fire = m_effects.at(m_fireEffectId);
        mob->armFire(fire.tickInterval, fire.tickAmount,
                     m_player->params().fireDurationSeconds);
    }
    // The AI's landed attacks damage the player (Phase 16's damage path
    // owns the flash/sound/death — updateSurvival polls the health).
    // Hostile damage is scaled by the difficulty (Phase 25); passive mobs
    // (attack_damage 0 in the data) pass the scale untouched.
    const float damageScale = def.properties.hostile
        ? hostileDamageScale(mobs.difficulty)
        : 1.0f;
    // Phase 46: a landed melee hit also applies the mob's on_hit_effect
    // (the spider's poison) — the effect name is init-cross-checked, so
    // idForName cannot fail here (the dead check guards both).
    const std::string hitEffectName = def.properties.hitEffectName;
    const double hitEffectDuration = def.properties.hitEffectDuration;
    const int hitEffectTier = def.properties.hitEffectTier;
    mob->setHitCallback(
        [this, damageScale, hitEffectName, hitEffectDuration,
         hitEffectTier, killerName = def.name](float amount) {
            if (m_player->isDead()) {
                return;
            }
            m_player->damage(amount * damageScale, false,
                             {Player::DamageSource::Mob, killerName});
            if (!hitEffectName.empty()) {
                // SURV-4: through the single choke point (the name is
                // init-cross-checked; the instant settlement is a no-op for
                // the pre-SURV-4 hit effects — the spider's poison has
                // none). SURV-6: the data's tier rides along (0 = the
                // pre-SURV-6 apply, bit-identical).
                applyPlayerEffect(hitEffectName, hitEffectDuration,
                                  hitEffectTier);
                syncAbsorption(); // Phase 72 (the pool takes the new total)
            }
        });
    // Ranged mobs (Phase 27, the skeleton): the AI's shot spawns an arrow
    // from the mob's head at the player's eye — the same Projectile the
    // bow fires (it sticks in blocks, ages out, and renders), flagged
    // hurtPlayer so the update pass sweeps it against the player too.
    // Damage = the data attack_damage × the difficulty scale (the melee
    // callback above uses the same scale). The raw pointer stays valid:
    // the mob lives in ents until the despawn pass removes it, and
    // the callback only runs while the mob is alive (runAi).
    if (def.properties.shootRange > 0.0f) {
        // V3-14b: the exploding shooter (the ghast) — the fireball's
        // parameters (damage 0 direct: the blast is the damage; the
        // hurtPlayer flag ON: the player contact is the blast's
        // trigger, the swept test's kill path explodes it at the
        // contact; the source name = the mob's id, the death line's
        // attribution). A normal arrow shooter (explodeRadius 0) keeps
        // the pre-V3-14b parameters bit-identically.
        const bool exploding = def.properties.explodeRadius > 0.0f;
        const float explodeRadius = def.properties.explodeRadius;
        const std::string shootSound = def.properties.shootSound;
        const float arrowDamage =
            exploding ? 0.0f : def.properties.attackDamage * damageScale;
        const float arrowSpeed = def.properties.shootSpeed;
        // Phase 42: the mob's arrows are full-power shots (power 1.0 =
        // the legacy knockback constants) and return the mob's data 'ammo'
        // item when a stuck one is picked up (registry: a ranged mob must
        // define it; init: the item exists).
        const std::string arrowAmmo = def.properties.ammoItem;
        // SURV-5: the mob's arrow effect (the skeleton's wither) — the
        // data pair captured like the hit effect above; the id resolves
        // at SHOT time (init cross-checked the name's existence, so
        // idForName cannot fail; empty = a pre-SURV-5 mob, the arrow
        // carries no effect, bit-identical).
        const std::string arrowEffectName = def.properties.arrowEffectName;
        const double arrowEffectDuration = def.properties.arrowEffectDuration;
        const int arrowEffectTier = def.properties.arrowEffectTier;
        MobEntity* raw = mob.get();
        mob->setShootCallback(
            [this, raw, &world, &ents, arrowSpeed, arrowDamage, arrowAmmo,
             arrowEffectName, arrowEffectDuration, arrowEffectTier,
             exploding, explodeRadius, shootSound]() {
            if (m_player->isDead() || raw->dead()) {
                return;
            }
            const Vec3 eye = raw->eyePosition();
            const Vec3 target = m_player->eyePosition();
            Vec3 toPlayer = target - eye;
            const float dist = std::sqrt(dot(toPlayer, toPlayer));
            if (dist < 1e-4f) {
                return;
            }
            // Phase 38 LOS gate: a wall between the two makes the arrow
            // stick and vanish on impact, so don't fire at all. The AI
            // already consumed the cooldown, so the skeleton retries after
            // the full interval (Minecraft's behavior: it keeps nocking
            // but never releases).
            if (!hasLineOfSight(world, m_blocks, eye, target)) {
                MC_LOG_DEBUG("skeleton shot blocked (no line of sight) from ("
                             + std::to_string(eye.x) + ", " +
                             std::to_string(eye.y) + ", " +
                             std::to_string(eye.z) + ") dist=" +
                             std::to_string(dist));
                return;
            }
            // Phase 38 leading: aim where the player WILL be when the
            // arrow arrives (computeAimDirection iterates the prediction
            // twice; for a stationary target it reproduces the Phase 27
            // arc-only aim bit-exactly, so standing players are hit exactly
            // as before).
            const Vec3 dir = computeAimDirection(eye, target,
                                                 m_player->velocity(),
                                                 arrowSpeed);
            // SURV-5: the arrow's effect (the wither on the skeleton) —
            // resolved to the registry id at shot time (init
            // cross-checked the name's existence; empty = -1 = no
            // effect, the pre-SURV-5 arrow).
            int effectId = -1;
            double effectDuration = 0.0;
            int effectTier = 0;
            if (!arrowEffectName.empty()) {
                effectId = m_effects.idForName(arrowEffectName);
                effectDuration = arrowEffectDuration;
                effectTier = arrowEffectTier;
            }
            // V3-14b: the fireball's parameters (the arrow's twin with
            // the blast — the ammo / effect are arrow-only: a fireball
            // carries neither, it carries the radius + the source name
            // the blast's death line reads). The trailing defaults keep
            // the normal arrow bit-identically (explodeRadius 0).
            auto arrow = std::make_unique<Projectile>(
                world, m_blocks, eye + dir * kArrowSpawnOffset, dir,
                arrowSpeed, arrowDamage, /*hurtPlayer=*/true,
                /*power=*/1.0f, exploding ? std::string {} : arrowAmmo,
                exploding ? -1 : effectId,
                exploding ? 0.0 : effectDuration,
                exploding ? 0 : effectTier,
                exploding ? explodeRadius : 0.0f,
                exploding ? raw->def().name : std::string {});
            arrow->setSource(raw);  // the hit test skips its shooter
            ents.push_back(std::move(arrow));
            // V3-14b: the shot's cue is data-driven (the skeleton's
            // "shoot" default; the ghast's pre-fireball roar).
            m_sound.play(shootSound);
            MC_LOG_DEBUG("mob shot: from (" + std::to_string(eye.x) +
                         ", " + std::to_string(eye.y) + ", " +
                         std::to_string(eye.z) + ") dist=" +
                         std::to_string(dist) + " dmg=" +
                         std::to_string(arrowDamage) +
                         (exploding ? " (fireball r=" +
                                          std::to_string(explodeRadius) + ")"
                                    : ""));
        });
    }
    // V2-14: the ambient sound (the bat's squeak — the data-driven general
    // mechanism, no species special-casing): wired for a mob with a data
    // `ambient_sound` (the name is init-cross-checked against the sound
    // directory — the checkSoundMaterials pattern), the flyCruise per-frame
    // roll plays it spatialized at the mob's current position (the
    // existing 16-block cutoff). A mob without the field never invokes it.
    if (!def.properties.ambientSoundName.empty()) {
        const std::string ambientName = def.properties.ambientSoundName;
        mob->setAmbientSoundCallback(
            [this, ambientName](Vec3 origin) {
                m_sound.play(ambientName, origin);
            });
    }
    // V3-10c: the teleport EXECUTION seam (the setShootCallback's game
    // side — the mob rolls its candidates through its OWN stream, the
    // game probes + lands them over the world). Wired for every
    // teleport-capable mob (the data pair's presence — the bit root for
    // the rest); the raw pointer stays valid (the mob lives in ents
    // until the despawn pass, the shoot callback's twin comment).
    if (def.properties.teleportIntervalMin > 0.0) {
        // The raw pointer (the unique_ptr is moved into ents below; the
        // object's address is stable until the despawn pass — the shoot
        // callback's capture discipline).
        MobEntity* raw = mob.get();
        mob->setTeleportCallback(
            [this, raw](const std::array<TeleportCandidate,
                                         kTeleportAttempts>& candidates) {
                return executeMobTeleport(raw, candidates);
            });
    }
    ents.push_back(std::move(mob));
}

void Game::drawMobs(const Mat4& view, const Mat4& projection) {
    // Mobs are always opaque (the model boxes carry no transparency), so
    // they draw with the opaque item pass. Dead mobs are removed in the
    // same frame's update, so a dead one is never rendered.
    //
    // ENT-1: an actively swinging mob (config on + the type has swing
    // data + the phase != 0) draws its per-entity DYNAMIC mesh (the
    // frame's vertices — the swing parts rotated, the rest verbatim);
    // every other mob takes the STATIC per-type cache (the fast path =
    // structural immunity: phase 0 is the identity pose, so the static
    // mesh is byte-identical to a phase-0 frame).
    for (const auto& entity : currentEntities()) {
        const MobEntity* mob =
            dynamic_cast<const MobEntity*>(entity.get());
        if (mob == nullptr) {
            continue;
        }
        const Mob& def = m_mobs.mobTypes.at(mob->typeId());
        const bool swinging =
            limbSwingActive(m_mobs.limbSwing, !def.model.swings.empty(),
                            mob->swingPhase());
        // V2-15: the WOOL VARIANT (the sheep — the data flag gate, no
        // species switch): a wool_drops mob's wool box (the model's
        // kWoolBoxName-named box) renders the INSTANCE's variant tile
        // (woolVariantTile — the instance-color dye variant, or the
        // bare skin tile after a shear) through the per-entity dynamic
        // assets (the swingMeshes paradigm: lazy build + despawn free,
        // the variant change = the re-upload / rebuild trigger). Every
        // non-wool mob takes the pre-V2-15 paths bit-identically (the
        // structural-immunity red line — the maps above are never even
        // touched).
        if (def.properties.woolDrops) {
            const std::string tile = mob->woolVariantTile();
            std::string& last = m_mobs.woolVariants[mob];
            if (last != tile) {
                // The variant changed since this entity's last draw
                // (a shear / dye / the regrow): the dynamic swing mesh's
                // VBO baked the PREVIOUS tile's UVs — drop it (the next
                // swing frame re-uploads from the variant's base) and
                // the static variant mesh is rebuilt lazily.
                m_mobs.swingMeshes.erase(mob);
                m_mobs.woolVariantMeshes.erase(mob);
                last = tile;
            }
        }
        const Mesh& mesh =
            def.properties.woolDrops
                ? (swinging ? swingMobMesh(
                                  *mob, def,
                                  variantSwingModel(
                                      def.id, mob->woolVariantTile()))
                            : woolVariantMesh(*mob, def))
                : (swinging ? swingMobMesh(*mob, def)
                            : mobMesh(mob->typeId()));
        if (!mesh.valid()) {
            continue;
        }
        // Bottom-center origin: translate to the mob, rotate by its facing
        // (camera yaw convention — the -Z face of a box is the front).
        const Mat4 model = Mat4::multiply(
            Mat4::translate(mob->position()), Mat4::rotateY(mob->facingYaw()));
        m_renderer.draw(mesh, m_basicShader, view, projection, model);
    }
}

void Game::drawCarriedBlocks(const Mat4& view, const Mat4& projection,
                             RenderPass pass) {
    // V3-10c: the carried block's overhead cube (the enderman's visual
    // read — see the declaration). The cube reuses the ITEM MESH's lazy
    // per-block build (the ground-drop's block cube — the same texture,
    // the same geometry: zero new mesh code) at the kCarryBlockScale
    // over the head, rotated by the mob's facing (the Minecraft "the
    // held block faces where the enderman faces" read). The pass routes
    // by the block's OWN render class (the item drop's twin: endstone
    // opaque, the chorus's cutout — the shipped carriable set's two
    // passes; a blend carriable would need the third call — the census
    // test's pin catches it). A mob without a carried block (the bit
    // root) never reaches the mesh build.
    for (const auto& entity : currentEntities()) {
        const MobEntity* mob =
            dynamic_cast<const MobEntity*>(entity.get());
        if (mob == nullptr || !mob->carried().valid()) {
            continue;
        }
        const Block& block = m_blocks.at(mob->carried());
        const RenderPass want =
            !block.properties.transparent
                ? RenderPass::Opaque
                : (block.properties.cutout ? RenderPass::Cutout
                                           : RenderPass::Blend);
        if (want != pass) {
            continue;
        }
        const Mesh& mesh = itemMesh(mob->carried());
        if (!mesh.valid()) {
            continue;
        }
        // The overhead center: the model's head top + the 0.5 gap (the
        // 2.9 enderman reads its block floating half a head above).
        const Vec3 p = mob->position();
        const Vec3 center {p.x,
                           p.y + mob->def().model.height + 0.5f, p.z};
        const Mat4 model = Mat4::multiply(
            Mat4::translate(center),
            Mat4::multiply(Mat4::rotateY(mob->facingYaw()),
                           Mat4::scale(kCarryBlockScale)));
        m_renderer.draw(mesh, m_basicShader, view, projection, model);
    }
}

void Game::drawMobShadows(const Mat4& view, const Mat4& projection) {
    // V2-6: the blob shadows — a flat double-sided translucent-black
    // quad under each mob (and the player, THIRD PERSON only — the
    // first-person view has no self-shadow, the MC look; the body's own
    // m_cameraMode != First gate is mirrored here). Pure rendering: the
    // geometry is a function of the entities' CURRENT positions + the
    // world's columns' ground projection (below)
    // (blobShadowCenter/Side, entity/blob_shadow.hpp) — zero new frame
    // state, frame-locked by construction (a render of frame N is a pure
    // function of N's entity state). Structural immunity: a no-input
    // run has no mobs (the spawn config's firstSpawnFrame keeps the
    // 60-frame baseline mob-free) AND is first person (the player's
    // shadow is gated off) = zero shadows = zero draws = the v2.5.0
    // pipeline bit-identical (the lazy quad is never even built).
    struct Shadow {
        Vec3 center;
        float side;
    };
    // The v3.53 follow-up (the user's field report 12-14): the
    // shadow's GROUND PROJECTION — the first solid-or-fluid top face
    // at or below the feet, within kShadowProjectDepth (the
    // blob_shadow.hpp's contract, the MC's blob's ray read). The old
    // floor(feet)+lift's form rode the FEET: a jump, a fall, the
    // creative's flight, and the perched's dragon all cast their quad
    // at foot level, IN THE AIR — "the shadows stick to the feet,
    // not the ground". A RESTING entity's supporting face = the
    // pre-fix's value's bit-identically (the standing's demos's
    // shadow's pixels and the no-mob's S1's anchor are structural);
    // only the airborne's shadows move. No ground within the depth
    // (the void, the deep shaft) = no quad (the skip is the named's
    // bound, the MC's fade's read). The scan is the entity's OWN
    // column (its chunk's loaded — an alive's entity's column is the
    // stream's authority) — the PITS 408⑥'s unloaded-void-read's
    // hazard is structurally out.
    const World& shadowWorld = currentWorld();
    auto supportTopFor = [&shadowWorld, this](const Vec3& pos)
        -> std::optional<float> {
        const int cx = static_cast<int>(std::floor(pos.x));
        const int cz = static_cast<int>(std::floor(pos.z));
        int cy = static_cast<int>(std::floor(pos.y));
        // Embedded in a solid (a transient step-up, a scene's edit):
        // the support is BELOW the body, not its cell's top — step
        // past the cell.
        if (m_blocks.at(shadowWorld.getBlock(cx, cy, cz)).properties.solid) {
            --cy;
        }
        for (int depth = 0; depth < kShadowProjectDepth && cy >= 0;
             ++depth, --cy) {
            const bool ground =
                m_blocks.at(shadowWorld.getBlock(cx, cy, cz))
                    .properties.solid ||
                shadowWorld.getFluid(cx, cy, cz) != 0;
            if (ground) {
                return static_cast<float>(cy + 1);
            }
        }
        return std::nullopt;
    };
    std::vector<Shadow> shadows;
    for (const auto& entity : currentEntities()) {
        const MobEntity* mob =
            dynamic_cast<const MobEntity*>(entity.get());
        if (mob == nullptr) {
            continue;
        }
        const std::optional<float> support =
            supportTopFor(mob->position());
        if (!support) {
            continue; // the void's no-shadow's bound
        }
        const Mob& def = m_mobs.mobTypes.at(mob->typeId());
        shadows.push_back({blobShadowCenter(mob->position(), *support),
                           blobShadowSide(def.model.width)});
    }
    // V3-12b: the LOCAL player's shadow (the third-person body — the
    // render follows the machine's own player; solo: the only player,
    // the pre-V3-12b value) — the ground projection's twin (the
    // creative's flight's shadow was the report's visible's face too).
    if (m_playerBody.modelLoaded && localPlayer() != nullptr &&
        m_cameraMode != CameraMode::First) {
        const std::optional<float> support =
            supportTopFor(localPlayer()->position());
        if (support) {
            shadows.push_back(
                {blobShadowCenter(localPlayer()->position(), *support),
                 blobShadowSide(m_playerBody.model.width)});
        }
    }
    if (shadows.empty()) {
        return; // no shadow to draw: the mesh stays unbuilt (immunity)
    }
    // The unlit solid-color path (the outline's pattern,
    // drawWorldOverlay): the UI shader with u_useTexture = 0 draws
    // u_color as-is — the translucent black (kMobShadowAlpha). Culling
    // OFF: the quad is double-sided (seen from below its plane it must
    // read the same). The caller's blend section composites it (depth
    // write off — it must not occlude; depth test on — hills hide it).
    const Mesh& mesh = mobShadowMesh();
    if (!mesh.valid()) {
        return;
    }
    m_uiShader.bind();
    m_uiShader.setUniform1i("u_texture", 0);
    m_uiShader.setUniform1i("u_useTexture", 0);
    m_uiShader.setUniform4f("u_color", 0.0f, 0.0f, 0.0f, kMobShadowAlpha);
    m_renderer.setCulling(false);
    for (const Shadow& s : shadows) {
        const Mat4 model =
            Mat4::multiply(Mat4::translate(s.center), Mat4::scale(s.side));
        m_renderer.draw(mesh, m_uiShader, view, projection, model);
    }
    m_renderer.setCulling(true);
}

const Mesh& Game::mobShadowMesh() {
    // The unit quad (side 1, corners at ±0.5 in y = 0) — scaled per
    // shadow by the model matrix (blobShadowSide). The vertex light
    // slots are unused (the unlit UI shader).
    if (m_mobShadowMesh.valid()) {
        return m_mobShadowMesh;
    }
    std::vector<MeshVertex> verts(4);
    const float c = 0.5f;
    verts[0].position = {-c, 0.0f, c};
    verts[1].position = {c, 0.0f, c};
    verts[2].position = {c, 0.0f, -c};
    verts[3].position = {-c, 0.0f, -c};
    for (MeshVertex& v : verts) {
        v.normal = Vec3::unitY();
    }
    auto r = m_mobShadowMesh.upload(verts, {0, 1, 2, 0, 2, 3});
    if (!r.ok()) {
        MC_LOG_ERROR("Mob shadow mesh build failed: " +
                     r.error().describe());
    }
    return m_mobShadowMesh;
}

const Mesh& Game::mobMesh(MobID id) {
    auto it = m_mobs.mobMeshes.find(id);
    if (it != m_mobs.mobMeshes.end()) {
        return it->second;
    }
    Mesh& mesh = m_mobs.mobMeshes[id];
    const ItemMeshGeometry geom =
        makeMobModelGeometry(m_mobs.mobTypes.at(id).model, m_atlas.layout());
    auto r = mesh.upload(geom.vertices, geom.indices);
    if (!r.ok()) {
        MC_LOG_ERROR("Mob mesh build failed for mob '" +
                     m_mobs.mobTypes.at(id).name + "': " + r.error().describe());
    }
    return mesh;
}

const Mesh& Game::swingMobMesh(const MobEntity& mob, const Mob& def) {
    // The per-type swing geometry (built once, lazily) + this frame's
    // vertices (the pure buildSwingFrame into the shared scratch) + the
    // per-entity dynamic mesh (allocated on the first swing frame; its
    // VBO is rewritten every frame afterwards — the topology is static,
    // so the IBO/VAO are never touched again).
    return swingMobMesh(mob, def, swingModel(def.id));
}

const Mesh& Game::swingMobMesh(const MobEntity& mob, const Mob& def,
                               const SwingModel& sm) {
    // The swingMobMesh core over a CALLER-PROVIDED swing model (V2-15:
    // the wool variant's per-(type, tile) base — the per-entity dynamic
    // mesh's upload reads sm.base, so the variant's UVs ride the same
    // VBO rewrite; the variant-change re-upload trigger is drawMobs'
    // job, the swingMeshes erase above).
    buildSwingFrame(sm, mob.swingPhase(), m_mobs.swingFrameVerts);
    Mesh& mesh = m_mobs.swingMeshes[&mob];
    if (!mesh.valid()) {
        auto r = mesh.uploadDynamic(sm.base, sm.indices);
        if (!r.ok()) {
            MC_LOG_ERROR("Mob swing mesh build failed for mob '" + def.name +
                         "': " + r.error().describe());
        }
    }
    mesh.updateVertices(m_mobs.swingFrameVerts);
    return mesh;
}

const SwingModel& Game::swingModel(MobID id) {
    auto it = m_mobs.swingModels.find(id);
    if (it != m_mobs.swingModels.end()) {
        return it->second;
    }
    SwingModel& sm = m_mobs.swingModels[id];
    sm = buildSwingModel(m_mobs.mobTypes.at(id).model, m_atlas.layout());
    return sm;
}

// -- V2-15: the wool variant's render builders (the sheep — the data-
// flag gated; drawMobs is the only consumer) ----------------------------

const Mesh& Game::woolVariantMesh(const MobEntity& mob, const Mob& def) {
    // The per-entity STATIC variant mesh (the swingMeshes twin — lazy
    // build on the first resting frame, GL buffers freed in the
    // updateEntities despawn rebuild). drawMobs guarantees the entry is
    // CURRENT (it erases the key on a variant change before calling),
    // so an invalid entry here is simply the first build.
    Mesh& mesh = m_mobs.woolVariantMeshes[&mob];
    if (!mesh.valid()) {
        const ItemMeshGeometry geom = makeMobModelGeometry(
            withWoolVariantTile(def.model, mob.woolVariantTile()),
            m_atlas.layout());
        auto r = mesh.upload(geom.vertices, geom.indices);
        if (!r.ok()) {
            MC_LOG_ERROR("Wool variant mesh build failed for mob '" +
                         def.name + "': " + r.error().describe());
        }
    }
    return mesh;
}

const SwingModel& Game::variantSwingModel(MobID id, const std::string& tile) {
    // The per-(type, variant-tile) swing geometry (the swingModels twin,
    // the key extended with the tile): the model's wool box rebuilt with
    // the variant's UVs, built once per (type, tile) pair — session-
    // scoped like swingModels (15 dye variants + the bare tile per wool
    // type: a handful of entries, no per-entity cleanup, the type-level
    // cache's discipline).
    const std::string key = std::to_string(id.value) + ":" + tile;
    auto it = m_mobs.variantSwingModels.find(key);
    if (it != m_mobs.variantSwingModels.end()) {
        return it->second;
    }
    SwingModel& sm = m_mobs.variantSwingModels[key];
    sm = buildSwingModel(withWoolVariantTile(m_mobs.mobTypes.at(id).model,
                                             tile),
                         m_atlas.layout());
    return sm;
}

void Game::drawPlayerBody(const Mat4& view, const Mat4& projection) {
    // UX-3: the player's world-space body draws ONLY in third person
    // (m_cameraMode != First). UX-3 ships the mode constant at First, so
    // this returns immediately on EVERY run — the no-input baseline is
    // byte-identical (the structural-immunity root). The held hand (the
    // first-person view model, drawHeldHand) is untouched by this
    // function.
    // V3-12b: the ×N form — the LOCAL player's body keeps the UX-3
    // gate + the swing-aware mesh (the per-frame dynamic VBO); the
    // REMOTE player's body always draws in the STATIC rest pose (the
    // swing VBO is a single instance — the per-player swing is the 12c
    // extension, the documented 12b deviation). Solo: one local player,
    // the pre-V3-12b sequence byte-identically.
    if (!m_playerBody.modelLoaded || m_players.empty()) {
        return;
    }
    for (std::size_t i = 0; i < m_players.size(); ++i) {
        Player& p = *m_players[i];
        const bool isLocal = (i == static_cast<std::size_t>(m_localSlot));
        if (isLocal && m_cameraMode == CameraMode::First) {
            continue;
        }
        // The ENT-1 pattern: an actively swinging player (the model has
        // swing data + the phase != 0) draws the per-frame DYNAMIC mesh
        // (the swing parts rotated about their pivots, the rest
        // verbatim); the rest pose (phase 0 = the identity pose) draws
        // the STATIC cache — byte-identical. The remote body's rest
        // pose is its always-state (the swing's 12c extension).
        const Mesh& mesh =
            (isLocal && limbSwingActive(true,
                                        !m_playerBody.model.swings.empty(),
                                        p.swingPhase()))
                ? playerBodySwingMesh()
                : playerBodyMesh();
        if (!mesh.valid()) {
            continue;
        }
        // Bottom-center origin (the player's AABB position — the Entity
        // convention), rotated by the player's yaw (the mob's facingYaw
        // convention: yaw 0 = facing -Z, the box's -Z face is the front).
        const Mat4 model = Mat4::multiply(Mat4::translate(p.position()),
                                          Mat4::rotateY(p.yaw));
        // Zero per-draw uniforms (the drawMobs pattern, the function
        // right above in the same pass): the render pass set
        // u_useTexture = 1 and bound the atlas at the top, and the bake
        // is skyLight = 1.0 / blockLight = 0 (makeMobModelGeometry — the
        // mobs' always-bright convention; the PRE-6 / LGT-4 world-light
        // override is NOT applied, the documented deviation shared with
        // the mobs).
        m_renderer.draw(mesh, m_basicShader, view, projection, model);
    }
}

const Mesh& Game::playerBodyMesh() {
    if (m_playerBody.mesh.valid()) {
        return m_playerBody.mesh;
    }
    const ItemMeshGeometry geom =
        makeMobModelGeometry(m_playerBody.model, m_atlas.layout());
    auto r = m_playerBody.mesh.upload(geom.vertices, geom.indices);
    if (!r.ok()) {
        MC_LOG_ERROR("Player body mesh build failed: " +
                     r.error().describe());
    }
    return m_playerBody.mesh;
}

const Mesh& Game::playerBodySwingMesh() {
    // swingMobMesh mirrored for the single instance: the per-frame
    // vertices (buildSwingFrame into this body's scratch) rewrite the
    // dynamic VBO (the topology is static — the IBO/VAO are never
    // touched again).
    const SwingModel& sm = playerBodySwingModel();
    buildSwingFrame(sm, m_player->swingPhase(), m_playerBody.swingFrameVerts);
    if (!m_playerBody.swingMesh.valid()) {
        auto r = m_playerBody.swingMesh.uploadDynamic(sm.base, sm.indices);
        if (!r.ok()) {
            MC_LOG_ERROR("Player body swing mesh build failed: " +
                         r.error().describe());
        }
    }
    m_playerBody.swingMesh.updateVertices(m_playerBody.swingFrameVerts);
    return m_playerBody.swingMesh;
}

const SwingModel& Game::playerBodySwingModel() {
    // Built lazily on the first swing frame (only reachable when the
    // model has swing data — the draw gate above), so parts.empty() is
    // the not-built marker (a swing-less model never comes here).
    if (m_playerBody.swingModel.parts.empty()) {
        m_playerBody.swingModel =
            buildSwingModel(m_playerBody.model, m_atlas.layout());
    }
    return m_playerBody.swingModel;
}

const Mesh& Game::firstPersonArmMesh() {
    // V2-6: the first-person arm — the player model's 'arm_r' box
    // (data/player_body.json — init-validated to exist), re-centered at
    // the origin (the pose is firstPersonArmLocal's, in the camera
    // frame) through the shared box-model pipeline: the Steve-skin
    // pa_arm tile on every face (ZERO new texture — the V2-2 tile the
    // third-person arms already use; its lower rows are the skin, so
    // the hand reads as a skin hand) + full sky light baked (the
    // always-bright hand — the mob / player-body convention, the
    // documented deviation shared with them). Built LAZILY on the first
    // locked first-person frame: a no-input run never builds it (the
    // structural-immunity root — zero GL calls at all).
    if (m_playerBody.armMesh.valid()) {
        return m_playerBody.armMesh;
    }
    MobModel arm;
    arm.width = m_playerBody.model.width;
    arm.height = m_playerBody.model.height;
    for (const MobBox& box : m_playerBody.model.boxes) {
        if (box.name == "arm_r") {
            MobBox centered = box;
            centered.center = Vec3::zero();
            arm.boxes.push_back(centered);
            break;
        }
    }
    if (arm.boxes.empty()) {
        // Unreachable: init rejects a player model without 'arm_r'.
        return m_playerBody.armMesh;
    }
    const ItemMeshGeometry geom =
        makeMobModelGeometry(arm, m_atlas.layout());
    auto r = m_playerBody.armMesh.upload(geom.vertices, geom.indices);
    if (!r.ok()) {
        MC_LOG_ERROR("First-person arm mesh build failed: " +
                     r.error().describe());
    }
    return m_playerBody.armMesh;
}

void Game::drawArrows(const Mat4& view, const Mat4& projection) {
    // The arrows render in the basic shader's solid-color path (v1 has no
    // arrow texture): u_useTexture is per-program state shared with every
    // textured draw of the frame, so it is switched here and restored
    // immediately (the next pass, the particles, samples the atlas).
    // PRE-9: each arrow is THREE parts (the brown shaft, the gray tip,
    // the white fletching) — three single-color draws per arrow (the
    // classic MC arrow colors).
    buildArrowMeshes();
    buildFireballMesh(); // V3-14b: the fireball's glow cube (lazy twin)
    if (!m_arrowShaftMesh.valid() || !m_arrowTipMesh.valid() ||
        !m_arrowFletchMesh.valid()) {
        return;
    }
    // The program is UNBOUND here: Renderer::draw binds/unbinds around
    // every draw, and the last textured draw of the opaque pass left it
    // off. Setting a uniform on an unbound program is
    // GL_INVALID_OPERATION, so bind it for the switch (uniforms persist
    // on the program object; the next pass re-binds per draw).
    m_basicShader.bind();
    m_basicShader.setUniform1i("u_useTexture", 0);
    m_basicShader.setUniform1f("u_alpha", 1.0f); // arrows are opaque
    for (const auto& entity : currentEntities()) {
        const Projectile* arrow =
            dynamic_cast<const Projectile*>(entity.get());
        if (arrow == nullptr) {
            continue;
        }
        // V3-14b: the fireball (the exploding shooter's projectile) —
        // the glow cube, a single solid-color draw (no orientation: a
        // blob reads as a sphere from any heading; no sticking either —
        // it explodes at the impact, so a stuck fireball never renders).
        if (arrow->explodes()) {
            if (!m_fireballMesh.valid()) {
                continue;
            }
            const Vec3 fc = arrow->position() +
                            Vec3 {0.0f, Projectile::kSize * 0.5f, 0.0f};
            m_basicShader.bind();
            m_basicShader.setUniform3f("u_color", kFireballColorR,
                                       kFireballColorG, kFireballColorB);
            m_renderer.draw(m_fireballMesh, m_basicShader, view, projection,
                            Mat4::translate(fc));
            continue;
        }
        // V3-10b: the ender pearl (the teleporting thrower) — the
        // fireball's glow cube REUSED at the smaller draw scale in the
        // pearl's teal (a stuck pearl never renders: it teleports at
        // the impact, the fireball's twin).
        if (arrow->teleports()) {
            if (!m_fireballMesh.valid()) {
                continue;
            }
            const Vec3 pc = arrow->position() +
                            Vec3 {0.0f, Projectile::kSize * 0.5f, 0.0f};
            m_basicShader.bind();
            m_basicShader.setUniform3f("u_color", kPearlColorR, kPearlColorG,
                                       kPearlColorB);
            m_renderer.draw(
                m_fireballMesh, m_basicShader, view, projection,
                Mat4::multiply(Mat4::translate(pc),
                               Mat4::scale(kPearlDrawScale)));
            continue;
        }
        // Collision-box center (the box is kSize tall; the part meshes
        // are centered on the origin) oriented along the travel direction
        // (local -Z). A stuck arrow (Phase 24) keeps the pre-impact
        // direction for the orientation — the collision resolver zeroed
        // the blocked axis of the live velocity. Dead arrows are removed
        // in this frame's update, so a dead one is never rendered.
        const Vec3 c = arrow->position() +
                       Vec3 {0.0f, Projectile::kSize * 0.5f, 0.0f};
        const Vec3 dir =
            arrow->stuck() ? arrow->stuckDir() : arrow->velocity();
        const auto [yaw, pitch] = arrowOrientation(dir);
        const Mat4 model = Mat4::multiply(
            Mat4::multiply(Mat4::translate(c), Mat4::rotateY(yaw)),
            Mat4::rotateX(pitch));
        // Three parts, one color each (re-bind before each: the draw
        // unbinds, and u_color is per-part).
        m_basicShader.bind();
        m_basicShader.setUniform3f("u_color", kArrowShaftColorR,
                                   kArrowShaftColorG, kArrowShaftColorB);
        m_renderer.draw(m_arrowShaftMesh, m_basicShader, view, projection,
                        model);
        m_basicShader.bind();
        m_basicShader.setUniform3f("u_color", kArrowTipColorR,
                                   kArrowTipColorG, kArrowTipColorB);
        m_renderer.draw(m_arrowTipMesh, m_basicShader, view, projection, model);
        m_basicShader.bind();
        m_basicShader.setUniform3f("u_color", kArrowFletchColorR,
                                   kArrowFletchColorG, kArrowFletchColorB);
        m_renderer.draw(m_arrowFletchMesh, m_basicShader, view, projection,
                        model);
    }
    // Re-bind for the restore: the last arrow draw (if any) unbound the
    // program.
    m_basicShader.bind();
    m_basicShader.setUniform1i("u_useTexture", 1);
    m_basicShader.unbind();
}

void Game::buildArrowMeshes() {
    // Idempotent: build the three arrow-part meshes once (the pure
    // makeArrowGeometry — the brown shaft box, the gray tip pyramid, the
    // white fletching box).
    if (m_arrowShaftMesh.valid() && m_arrowTipMesh.valid() &&
        m_arrowFletchMesh.valid()) {
        return;
    }
    const ArrowGeometry geom = makeArrowGeometry();
    const auto rShaft =
        m_arrowShaftMesh.upload(geom.shaft.vertices, geom.shaft.indices);
    const auto rTip =
        m_arrowTipMesh.upload(geom.tip.vertices, geom.tip.indices);
    const auto rFletch = m_arrowFletchMesh.upload(geom.fletching.vertices,
                                                  geom.fletching.indices);
    if (!rShaft.ok()) {
        MC_LOG_ERROR("Arrow shaft mesh build failed: " +
                     rShaft.error().describe());
    }
    if (!rTip.ok()) {
        MC_LOG_ERROR("Arrow tip mesh build failed: " + rTip.error().describe());
    }
    if (!rFletch.ok()) {
        MC_LOG_ERROR("Arrow fletching mesh build failed: " +
                     rFletch.error().describe());
    }
}

void Game::buildFireballMesh() {
    // V3-14b: the fireball's glow cube (the arrow parts' lazy-build
    // twin — idempotent, the pure makeFireballGeometry).
    if (m_fireballMesh.valid()) {
        return;
    }
    const ItemMeshGeometry geom = makeFireballGeometry();
    const auto r = m_fireballMesh.upload(geom.vertices, geom.indices);
    if (!r.ok()) {
        MC_LOG_ERROR("Fireball mesh build failed: " + r.error().describe());
    }
}

void Game::drawExpOrbs(const Mat4& view, const Mat4& projection) {
    // V2-11 (XP): the experience orbs in the basic shader's solid-color
    // path (u_useTexture = 0 + u_color = the fixed MC green — the
    // arrows' precedent; zero new texture, zero new atlas item). The
    // program is BOUND first: Renderer::draw unbinds the program after
    // every draw, and a uniform call on an unbound program is
    // GL_INVALID_OPERATION (the drawArrows pattern).
    //
    // The orb does not EMIT light (the Minecraft orb lights nothing —
    // no lighting update on spawn, by construction). Its RENDER takes
    // the light of the cell it sits in through the PRE-6 per-draw
    // override (the itemDropLight pattern — the same sampling, via
    // entityCenterCell: bright by day, moonlit by night, dark in a
    // cave). The override uniform is per-program persistent state
    // (Renderer::draw unbinds after every draw), so it is reset to 0
    // after EVERY orb draw — a leak would light the next draw (the
    // item-pass discipline).
    //
    // Structural immunity: a no-input run has zero orbs (the grant
    // points need a smelt completion / a mob death / a break — the
    // quiet gate config is mob-free and the world events are
    // input-driven), so this returns before building the mesh — the
    // v2.10.0 pipeline is byte-identical (the HUD bar is the documented
    // pixel exception, the gate-182 re-anchor).
    bool any = false;
    for (const auto& entity : currentEntities()) {
        if (dynamic_cast<const ExpOrbEntity*>(entity.get()) != nullptr) {
            any = true;
            break;
        }
    }
    if (!any) {
        return; // no orb in the list: zero draws, mesh never built
    }
    const Mesh& mesh = expOrbMesh();
    if (!mesh.valid()) {
        return;
    }
    m_basicShader.bind();
    m_basicShader.setUniform1i("u_useTexture", 0);
    m_basicShader.setUniform1f("u_alpha", 1.0f); // orbs are opaque
    m_basicShader.setUniform3f("u_color", ExpOrbEntity::kColorR,
                               ExpOrbEntity::kColorG, ExpOrbEntity::kColorB);
    for (const auto& entity : currentEntities()) {
        const ExpOrbEntity* orb =
            dynamic_cast<const ExpOrbEntity*>(entity.get());
        if (orb == nullptr) {
            continue;
        }
        // The cube's center (bottom-center + kSize/2 — the item cube's
        // draw convention). No bob: the orb is a solid ball at rest
        // (the item's bob/spin are the item's visual, not the orb's).
        const Vec3 c = orb->position() +
                       Vec3 {0.0f, ExpOrbEntity::kSize * 0.5f, 0.0f};
        const Mat4 model = Mat4::translate(c);
        const BlockPos cell =
            entityCenterCell(orb->position(), orb->height());
        const float sky = static_cast<float>(
                              currentWorld().getSkyLight(cell.x, cell.y, cell.z)) /
                          static_cast<float>(kMaxLight);
        const float blockLight = static_cast<float>(
                                      currentWorld().getBlockLight(cell.x, cell.y,
                                                           cell.z)) /
                                 static_cast<float>(kMaxLight);
        m_basicShader.setUniform1i("u_useLightOverride", 1);
        m_basicShader.setUniform1f("u_lightOverrideSky", sky);
        m_basicShader.setUniform1f("u_lightOverrideBlock", blockLight);
        m_renderer.draw(mesh, m_basicShader, view, projection, model);
        // The reset (draw unbound the program — re-bind): the override
        // must not leak into the draws that follow.
        m_basicShader.bind();
        m_basicShader.setUniform1i("u_useLightOverride", 0);
    }
    // Re-bind for the restore: the last orb draw (if any) unbound the
    // program. The textured path is back for the passes that follow
    // (the drawArrows restore pattern).
    m_basicShader.bind();
    m_basicShader.setUniform1i("u_useTexture", 1);
    m_basicShader.unbind();
}

const Mesh& Game::expOrbMesh() {
    // The solid orb cube (makeExpOrbGeometry — the shared six-face
    // table at kSize, static per-orb-independent geometry): built
    // lazily on the first frame that has an orb (the mobShadowMesh
    // pattern — a no-input run never builds it).
    if (m_expOrbMesh.valid()) {
        return m_expOrbMesh;
    }
    const ItemMeshGeometry geom = makeExpOrbGeometry();
    auto r = m_expOrbMesh.upload(geom.vertices, geom.indices);
    if (!r.ok()) {
        MC_LOG_ERROR("Exp orb mesh build failed: " + r.error().describe());
    }
    return m_expOrbMesh;
}

const Mesh& Game::handIconMesh() {
    if (m_handIconMesh.valid()) {
        return m_handIconMesh;
    }
    // A unit quad in the local XY plane (z = 0), +Z-facing, CCW from the
    // front. Full-texture UVs (the per-item icon is bound at draw time);
    // the top edge (y = +0.5) is v = 0 so the icon is NOT flipped relative
    // to the 2D UI icon (the UI quad maps its top screen row to v = 0).
    // skyLight = blockLight = 1: the shader's LGT-3 light is
    // max(sky - (8.0/15.0) * (1 - dayFactor), block) = max(< 1, 1.0) =
    // 1.0 — the block-light side dominates at EVERY time of day (the
    // moonlit sky term is never >= 1.0), so the icon stays fully bright
    // at night like the 2D icon. The normal is +Y (NOT the geometric
    // +Z): the vertex shader derives faceShade from the model-rotated
    // normal, and +Y keeps it in the top-face bucket (1.0) through every
    // hand spin state — a geometric +Z normal would land in the 0.6 bucket
    // and dim the icon to 61 %.
    MeshVertex tl;
    tl.position = {-0.5f, 0.5f, 0.0f};
    tl.normal = {0.0f, 1.0f, 0.0f};
    tl.uv = {0.0f, 0.0f};
    tl.skyLight = 1.0f;
    tl.blockLight = 1.0f;
    MeshVertex tr;
    tr.position = {0.5f, 0.5f, 0.0f};
    tr.normal = {0.0f, 1.0f, 0.0f};
    tr.uv = {1.0f, 0.0f};
    tr.skyLight = 1.0f;
    tr.blockLight = 1.0f;
    MeshVertex br;
    br.position = {0.5f, -0.5f, 0.0f};
    br.normal = {0.0f, 1.0f, 0.0f};
    br.uv = {1.0f, 1.0f};
    br.skyLight = 1.0f;
    br.blockLight = 1.0f;
    MeshVertex bl;
    bl.position = {-0.5f, -0.5f, 0.0f};
    bl.normal = {0.0f, 1.0f, 0.0f};
    bl.uv = {0.0f, 1.0f};
    bl.skyLight = 1.0f;
    bl.blockLight = 1.0f;
    std::vector<MeshVertex> verts = {tl, tr, br, bl};
    std::vector<std::uint32_t> idx = {0, 3, 2, 0, 2, 1}; // CCW from +Z
    auto r = m_handIconMesh.upload(verts, idx);
    if (!r.ok()) {
        MC_LOG_ERROR("Hand icon mesh build failed: " + r.error().describe());
    }
    return m_handIconMesh;
}

// Phase 78: the four-slot icon row (Minecraft shows every cooking item
// on the campfire). One 0.35 icon per occupied slot, 0.3 apart in a 1x4
// row across the cell's upper half (total span 1.25 — a 0.5 icon leaves
// no room for four, so the icons shrink to fit; the small neighbour
// overlap is intentional adjacency).
inline constexpr float kCampfireIconScale = 0.35f;
inline constexpr float kCampfireIconSpacing = 0.3f;

} // namespace mc
