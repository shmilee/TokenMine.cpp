#include "world/world.hpp"

#include <algorithm>

#include "world/lighting.hpp" // kMaxLight

namespace mc {

BlockID World::getBlock(int x, int y, int z) const {
    if (!isWorldYValid(y)) {
        return BlockID::air();
    }
    const BlockPos p{x, y, z};
    const ChunkPos cp = worldToChunk(p);
    const auto it = m_chunks.find(cp);
    if (it == m_chunks.end()) {
        return BlockID::air();
    }
    const BlockPos local = worldToChunkLocal(cp, p);
    return it->second.get(local.x, local.y, local.z);
}

std::uint8_t World::getSkyLight(int x, int y, int z) const {
    // V3-1 Phase B (D5): the skyless dimension (the nether) has no
    // daylight — the world top and the void around it read sky 0 (the
    // overworld's open-sky 15). The sky-light field is then structurally
    // 0 (no source propagates), so the day/night shader term and the
    // night floor are inert in the nether (the recon §七 two-site rule,
    // site 1 of 2 — site 2 is the lighting rescan's top source).
    const std::uint8_t voidSky = m_skyless ? 0 : kMaxLight;
    if (y < 0) {
        return 0; // below the world: nothing to light
    }
    if (y >= kWorldHeight) {
        return voidSky; // open sky above the world (the nether: 0)
    }
    const BlockPos p{x, y, z};
    const ChunkPos cp = worldToChunk(p);
    const auto it = m_chunks.find(cp);
    if (it == m_chunks.end()) {
        return voidSky; // void is open sky (the nether: 0)
    }
    const BlockPos local = worldToChunkLocal(cp, p);
    return it->second.skyLightAt(local.x, local.y, local.z);
}

std::uint8_t World::getBlockLight(int x, int y, int z) const {
    if (!isWorldYValid(y)) {
        return 0;
    }
    const BlockPos p{x, y, z};
    const ChunkPos cp = worldToChunk(p);
    const auto it = m_chunks.find(cp);
    if (it == m_chunks.end()) {
        return 0; // void emits no block light
    }
    const BlockPos local = worldToChunkLocal(cp, p);
    return it->second.blockLightAt(local.x, local.y, local.z);
}

bool World::setBlock(int x, int y, int z, BlockID id) {
    if (!isWorldYValid(y) || !id.valid()) {
        return false;
    }
    const BlockPos p{x, y, z};
    const ChunkPos cp = worldToChunk(p);
    Chunk& chunk = getOrCreateChunk(cp);
    const BlockPos local = worldToChunkLocal(cp, p);
    const BlockID before = chunk.get(local.x, local.y, local.z);
    chunk.set(local.x, local.y, local.z, id);
    // A block displaces any fluid in the cell (placing into water).
    const std::uint8_t displaced = chunk.fluidAt(local.x, local.y, local.z);
    if (displaced != 0) {
        chunk.setFluidAt(local.x, local.y, local.z, 0);
        // PIPE-3: the drain re-heat's active-set mirror.
        m_fluidActive[static_cast<std::size_t>(fluidKindOf(displaced))]
            .insert(cp);
        pruneFluidChunk(chunk, cp, fluidKindOf(displaced));
    }
    // A block change can UNSTICK fluid: support removed under a settled
    // (cold) sheet must still fall — force the target and its six
    // face-sharing chunks (the ones that hold fluid) through one
    // fluid-simulation walk on the next tick (Phase 99.8 activity gating).
    for (const FluidKind kind :
            {FluidKind::Water, FluidKind::Lava, FluidKind::Honey}) {
        chunk.invalidateFluidWalk(kind);
        // PIPE-3: the pending flag's active-set mirror — the target
        // UNCONDITIONALLY for both kinds (the chunk may not hold the kind;
        // the walk is then a no-op) ...
        m_fluidActive[static_cast<std::size_t>(kind)].insert(cp);
        const auto invalidate = [this, kind](const ChunkPos& q) {
            if (m_fluidChunks[static_cast<std::size_t>(kind)].count(q) != 0) {
                // ... and the six face neighbors under the SAME gate as the
                // flag (a chunk that holds the kind).
                m_fluidActive[static_cast<std::size_t>(kind)].insert(q);
                auto it = m_chunks.find(q);
                if (it != m_chunks.end()) {
                    it->second.invalidateFluidWalk(kind);
                }
            }
        };
        invalidate({cp.x - 1, cp.y, cp.z});
        invalidate({cp.x + 1, cp.y, cp.z});
        invalidate({cp.x, cp.y - 1, cp.z});
        invalidate({cp.x, cp.y + 1, cp.z});
        invalidate({cp.x, cp.y, cp.z - 1});
        invalidate({cp.x, cp.y, cp.z + 1});
    }
    markNeighborChunksDirty(local.x, local.y, local.z, cp);
    // PIPE-2: the cell-mutation observer (the save journal's choke
    // point). The block field is present only when the block value
    // actually changed (setBlock on the same id still returns true —
    // e.g. the air placement that drains a fluid cell); the fluid field
    // reports the displacement (level 0) — the internal setFluidAt
    // bypasses setFluid, so it is reported HERE (the double report).
    if (m_observer) {
        CellMutation mu;
        mu.pos = p;
        if (before != id) {
            mu.block = id;
        }
        if (displaced != 0) {
            mu.fluidCode = 0;
        }
        m_observer(mu);
    }
    return true;
}

std::uint8_t World::getFluid(int x, int y, int z) const {
    if (!isWorldYValid(y)) {
        return 0;
    }
    const BlockPos p{x, y, z};
    const ChunkPos cp = worldToChunk(p);
    const auto it = m_chunks.find(cp);
    if (it == m_chunks.end()) {
        return 0; // void is dry
    }
    const BlockPos local = worldToChunkLocal(cp, p);
    return fluidLevelOf(it->second.fluidAt(local.x, local.y, local.z));
}

std::uint8_t World::getFluidOfKind(int x, int y, int z,
                                   FluidKind kind) const {
    if (!isWorldYValid(y)) {
        return 0;
    }
    const BlockPos p{x, y, z};
    const ChunkPos cp = worldToChunk(p);
    const auto it = m_chunks.find(cp);
    if (it == m_chunks.end()) {
        return 0; // void is dry
    }
    const BlockPos local = worldToChunkLocal(cp, p);
    const std::uint8_t code = it->second.fluidAt(local.x, local.y, local.z);
    return fluidKindOf(code) == kind ? fluidLevelOf(code) : 0;
}

std::optional<FluidKind> World::getFluidKind(int x, int y, int z) const {
    if (!isWorldYValid(y)) {
        return std::nullopt;
    }
    const BlockPos p{x, y, z};
    const ChunkPos cp = worldToChunk(p);
    const auto it = m_chunks.find(cp);
    if (it == m_chunks.end()) {
        return std::nullopt; // void is dry
    }
    const BlockPos local = worldToChunkLocal(cp, p);
    const std::uint8_t code = it->second.fluidAt(local.x, local.y, local.z);
    return code == 0 ? std::optional<FluidKind>()
                     : std::optional<FluidKind>(fluidKindOf(code));
}

bool World::setFluid(int x, int y, int z, FluidKind kind,
                     std::uint8_t level) {
    if (!isWorldYValid(y) || level > kMaxFluidLevel) {
        return false;
    }
    const BlockPos p{x, y, z};
    const ChunkPos cp = worldToChunk(p);
    Chunk* chunk = findChunkMut(cp);
    if (chunk == nullptr) {
        return false; // no chunk: the void stays dry (never created here)
    }
    const BlockPos local = worldToChunkLocal(cp, p);
    const std::uint8_t code = chunk->fluidAt(local.x, local.y, local.z);
    if (level == 0) {
        // A zero level clears ONLY this kind (the other kind, if any,
        // stays). A no-op when this kind is not present at a positive
        // level.
        if (code == 0 || fluidKindOf(code) != kind) {
            return false;
        }
    } else {
        if (chunk->get(local.x, local.y, local.z) != BlockID::air()) {
            return false; // a block occupies the cell
        }
        if (fluidKindOf(code) == kind && fluidLevelOf(code) == level) {
            return false; // this kind's level is unchanged
        }
        // A positive level replaces any other kind in the cell.
    }
    chunk->setFluidAt(local.x, local.y, local.z, fluidCode(kind, level));
    // PIPE-3: the active-set mirror of setFluidAt's dual-kind re-heat
    // (`code` = the cell's OLD encoded byte, `level` = the new one).
    if (code != 0) {
        m_fluidActive[static_cast<std::size_t>(fluidKindOf(code))].insert(cp);
    }
    if (level > 0) {
        m_fluidActive[static_cast<std::size_t>(kind)].insert(cp);
    }
    if (level > 0) {
        addFluidChunk(cp, kind);
    } else {
        pruneFluidChunk(*chunk, cp, kind);
    }
    // PITS 490: the MESH's the churn's the twin's the gate's — (a)
    // the deep-noop's the provable's (the shared's fluid.hpp's
    // predicate's the light's pending's gate's the twin's — the
    // stale's light-0's face's renders identically's the exposure's
    // self-healing's the setBlock's re-mark's); (b) the CHURN-STEADY's
    // the bounded's (the cell's in the PREVIOUS tick's the changed's
    // set's the period-1's self-flicker's the witness's — the re-mesh's
    // the <=1-tick's phase's lag's the twin's the flicker's the
    // existing's; the first-touch's the pour's front's the settle's
    // final's + the game code's (the inFluidTick's false's) the mark's
    // the legacy's the untouched's). Null probe's + empty's memory's
    // = the legacy's mark-every-write's bit-for-bit's.
    const bool churnSteady = m_inFluidTick && m_prevFluidChanged.count(p) > 0;
    if (!churnSteady && (!m_meshInvisibleProbe || !m_meshInvisibleProbe(p))) {
        markNeighborChunksDirty(local.x, local.y, local.z, cp);
    }
    // PIPE-2: the cell-mutation observer — only on success (the no-op
    // returns above are silent: an unchanged cell is not a mutation).
    if (m_observer) {
        CellMutation mu;
        mu.pos = p;
        mu.fluidCode = chunk->fluidAt(local.x, local.y, local.z); // after
        m_observer(mu);
    }
    return true;
}

std::uint8_t World::getBlockState(int x, int y, int z) const {
    if (!isWorldYValid(y)) {
        return Chunk::kBlockStateUnset; // the void reads "unset"
    }
    const BlockPos p{x, y, z};
    const ChunkPos cp = worldToChunk(p);
    const auto it = m_chunks.find(cp);
    if (it == m_chunks.end()) {
        return Chunk::kBlockStateUnset; // uncreated reads "unset"
    }
    const BlockPos local = worldToChunkLocal(cp, p);
    return it->second.stateAt(local.x, local.y, local.z);
}

bool World::setBlockState(int x, int y, int z, std::uint8_t state) {
    // ENT-2: the World holds no registry, so this validates the STORE
    // domain only (< 255 = not the unset sentinel) + y + existence +
    // no-change; the [0, stateCount) range is the writers' job (the game's
    // choke point / rotation / save parse — see world.hpp).
    if (!isWorldYValid(y) || state >= Chunk::kBlockStateUnset) {
        return false;
    }
    const BlockPos p{x, y, z};
    const ChunkPos cp = worldToChunk(p);
    Chunk* chunk = findChunkMut(cp);
    if (chunk == nullptr) {
        return false; // no chunk (the void is never created here)
    }
    const BlockPos local = worldToChunkLocal(cp, p);
    if (chunk->stateAt(local.x, local.y, local.z) == state) {
        return false; // unchanged
    }
    chunk->setState(local.x, local.y, local.z, state);
    markNeighborChunksDirty(local.x, local.y, local.z, cp);
    return true;
}

Chunk& World::getOrCreateChunk(const ChunkPos& pos) {
    auto it = m_chunks.find(pos);
    if (it != m_chunks.end()) {
        return it->second;
    }
    Chunk& chunk = m_chunks.emplace(pos, Chunk()).first->second;
    // A fresh chunk is dirty by construction: the mesh pass must visit it.
    m_dirtyChunks.insert(pos);
    if (m_generator) {
        m_generator(chunk, pos);
    }
    // Generated terrain can carry fluid (sea water, lava lakes):
    // register the new chunk for the fluid simulation's chunk sets.
    scanFluidChunks(chunk, pos);
    // The new chunk changes its fluid neighbors' feasibility (a settled
    // cold frontier that the void kept rejecting can now advance; see
    // wakeFluidChunks): force their one re-walk.
    wakeFluidChunks(pos);
    return chunk;
}

bool World::insertChunk(const ChunkPos& pos, Chunk&& chunk) {
    auto result = m_chunks.emplace(pos, std::move(chunk));
    if (!result.second) {
        return false; // the chunk already exists; nothing was inserted
    }
    // The incoming chunk may carry fluid (generated sea water, a lava
    // lake): register it for the fluid simulation's chunk sets.
    scanFluidChunks(result.first->second, pos);
    // The new chunk changes its fluid neighbors' feasibility (a settled
    // cold frontier that the void kept rejecting can now advance; see
    // wakeFluidChunks): force their one re-walk.
    wakeFluidChunks(pos);
    // The chunk (a fresh Chunk is dirty by construction) and every
    // face-sharing existing neighbor need a re-mesh: the neighbors'
    // boundary faces were decided against the void before the new chunk
    // existed.
    m_dirtyChunks.insert(pos);
    const auto mark = [this](const ChunkPos& p) {
        auto it = m_chunks.find(p);
        if (it != m_chunks.end()) {
            it->second.markDirty();
            m_dirtyChunks.insert(p);
        }
    };
    mark({pos.x - 1, pos.y, pos.z});
    mark({pos.x + 1, pos.y, pos.z});
    mark({pos.x, pos.y - 1, pos.z});
    mark({pos.x, pos.y + 1, pos.z});
    mark({pos.x, pos.y, pos.z - 1});
    mark({pos.x, pos.y, pos.z + 1});
    return true;
}

void World::insertSnapshotChunk(const ChunkPos& pos, const Chunk& chunk) {
    // emplace (no scanFluidChunks / no dirty marking): the snapshot's
    // maintenance indexes are never read (see the header). A pre-existing
    // pos is left as-is (a snapshot is built once, from an empty World).
    m_chunks.emplace(pos, chunk);
}

bool World::eraseChunk(const ChunkPos& pos) {
    auto it = m_chunks.find(pos);
    if (it == m_chunks.end()) {
        return false; // nothing to drop
    }
    // The chunk leaves the fluid simulation's chunk sets (its fluid, if
    // any, is dropped with it) — and the per-kind ACTIVE sets (PIPE-3):
    // an unloaded chunk's stale entry would otherwise linger.
    m_fluidChunks[static_cast<std::size_t>(FluidKind::Water)].erase(pos);
    m_fluidChunks[static_cast<std::size_t>(FluidKind::Lava)].erase(pos);
    m_fluidActive[static_cast<std::size_t>(FluidKind::Water)].erase(pos);
    m_fluidActive[static_cast<std::size_t>(FluidKind::Lava)].erase(pos);
    // The six face-sharing SURVIVING neighbors re-expose their boundary
    // faces (the erased chunk now reads as the air void): re-mesh them.
    const auto mark = [this](const ChunkPos& p) {
        auto jt = m_chunks.find(p);
        if (jt != m_chunks.end()) {
            jt->second.markDirty();
            m_dirtyChunks.insert(p);
        }
    };
    mark({pos.x - 1, pos.y, pos.z});
    mark({pos.x + 1, pos.y, pos.z});
    mark({pos.x, pos.y - 1, pos.z});
    mark({pos.x, pos.y + 1, pos.z});
    mark({pos.x, pos.y, pos.z - 1});
    mark({pos.x, pos.y, pos.z + 1});
    m_chunks.erase(it);
    m_dirtyChunks.erase(pos);
    return true;
}

const Chunk* World::findChunk(const ChunkPos& pos) const {
    const auto it = m_chunks.find(pos);
    return it == m_chunks.end() ? nullptr : &it->second;
}

Chunk* World::findChunkMut(const ChunkPos& pos) {
    auto it = m_chunks.find(pos);
    return it == m_chunks.end() ? nullptr : &it->second;
}

bool World::hasChunk(const ChunkPos& pos) const {
    return m_chunks.count(pos) != 0;
}

bool World::columnComplete(int cx, int cz) const {
    constexpr int kVertical = kWorldHeight / kChunkSize;
    for (int cy = 0; cy < kVertical; ++cy) {
        if (m_chunks.find({cx, cy, cz}) == m_chunks.end()) {
            return false;
        }
    }
    return true;
}

void World::ensureColumn(int cx, int cz) {
    constexpr int kVertical = kWorldHeight / kChunkSize;
    for (int cy = 0; cy < kVertical; ++cy) {
        getOrCreateChunk({cx, cy, cz});
    }
}

std::vector<ChunkPos> World::chunkPositions() const {
    std::vector<ChunkPos> positions;
    positions.reserve(m_chunks.size());
    for (const auto& [pos, chunk] : m_chunks) {
        positions.push_back(pos);
    }
    std::sort(positions.begin(), positions.end());
    return positions;
}

void World::clear() {
    m_chunks.clear();
    m_fluidChunks = {};
    m_fluidActive = {};
    m_dirtyChunks.clear();
}

void World::clearChunkDirty(const ChunkPos& pos) {
    auto it = m_chunks.find(pos);
    if (it != m_chunks.end()) {
        it->second.clearDirty();
    }
    m_dirtyChunks.erase(pos);
}

void World::markChunkDirty(const ChunkPos& pos) {
    auto it = m_chunks.find(pos);
    if (it == m_chunks.end()) {
        return; // a missing chunk is not meshed; nothing to flag
    }
    it->second.markDirty();
    m_dirtyChunks.insert(pos);
}

std::vector<ChunkPos> World::fluidChunkPositions(FluidKind kind) const {
    const std::set<ChunkPos>& s =
        m_fluidChunks[static_cast<std::size_t>(kind)];
    return {s.begin(), s.end()};
}

void World::addFluidChunk(const ChunkPos& pos, FluidKind kind) {
    m_fluidChunks[static_cast<std::size_t>(kind)].insert(pos);
}

void World::pruneFluidChunk(const Chunk& chunk, const ChunkPos& pos,
                            FluidKind kind) {
    // The cell that just lost the kind is known (the caller drained it);
    // the question is whether ANY other cell still holds it. A kVolume
    // scan on drains only (rare; a few microseconds).
    const std::uint8_t* fluid = chunk.fluidData();
    for (int i = 0; i < Chunk::kVolume; ++i) {
        if (fluidKindOf(fluid[i]) == kind && fluidLevelOf(fluid[i]) > 0) {
            return; // the chunk still holds the kind
        }
    }
    m_fluidChunks[static_cast<std::size_t>(kind)].erase(pos);
}

void World::scanFluidChunks(Chunk& chunk, const ChunkPos& pos) {
    const std::uint8_t* fluid = chunk.fluidData();
    bool water = false;
    bool lava = false;
    for (int i = 0; i < Chunk::kVolume; ++i) {
        if (fluid[i] == 0) {
            continue;
        }
        if (fluidKindOf(fluid[i]) == FluidKind::Water) {
            water = true;
        } else {
            lava = true;
        }
    }
    if (water) {
        addFluidChunk(pos, FluidKind::Water);
        m_fluidActive[static_cast<std::size_t>(FluidKind::Water)].insert(pos);
        chunk.setFluidHot(FluidKind::Water); // never simulated: first tick walks it
    }
    if (lava) {
        addFluidChunk(pos, FluidKind::Lava);
        m_fluidActive[static_cast<std::size_t>(FluidKind::Lava)].insert(pos);
        chunk.setFluidHot(FluidKind::Lava); // never simulated: first tick walks it
    }
}

void World::wakeFluidChunks(const ChunkPos& pos) {
    // The new chunk itself + its six face-sharing neighbors: the only
    // chunks whose fluid the just-appeared chunk can unstick (a flow
    // write crosses at most one chunk boundary per tick, so a farther
    // fluid chunk is unaffected by this one's appearance).
    const ChunkPos cells[7] = {
        pos, {pos.x - 1, pos.y, pos.z}, {pos.x + 1, pos.y, pos.z},
        {pos.x, pos.y - 1, pos.z}, {pos.x, pos.y + 1, pos.z},
        {pos.x, pos.y, pos.z - 1}, {pos.x, pos.y, pos.z + 1},
    };
    for (const FluidKind kind :
            {FluidKind::Water, FluidKind::Lava, FluidKind::Honey}) {
        for (const ChunkPos& q : cells) {
            // Only a chunk that HOLDS the kind has fluid this wake can
            // unstick (the setBlock UNSTICK pass's neighbor gate); the
            // existence check is the belt (a neighbor of an erased
            // column's edge may be void).
            if (m_fluidChunks[static_cast<std::size_t>(kind)].count(q) == 0) {
                continue;
            }
            // PIPE-3: the active-set mirror, under the same gate as the
            // pending flag.
            m_fluidActive[static_cast<std::size_t>(kind)].insert(q);
            auto it = m_chunks.find(q);
            if (it != m_chunks.end()) {
                it->second.invalidateFluidWalk(kind);
            }
        }
    }
}

// A block sitting on a chunk face shares that face with the neighbor
// chunk; the neighbor's mesh may have culling decisions that now change.

void World::markNeighborChunksDirty(int lx, int ly, int lz,
                                    const ChunkPos& pos) {
    // The edited chunk itself (every caller wrote to it first) plus the
    // face-sharing neighbors on chunk edges — all into the dirty set the
    // mesh pass iterates.
    m_dirtyChunks.insert(pos);
    const auto mark = [this](const ChunkPos& p) {
        auto it = m_chunks.find(p);
        if (it != m_chunks.end()) {
            it->second.markDirty();
            m_dirtyChunks.insert(p);
        }
    };
    const int edge = kChunkSize - 1;
    if (lx == 0) {
        mark({pos.x - 1, pos.y, pos.z});
    }
    if (lx == edge) {
        mark({pos.x + 1, pos.y, pos.z});
    }
    if (ly == 0) {
        mark({pos.x, pos.y - 1, pos.z});
    }
    if (ly == edge) {
        mark({pos.x, pos.y + 1, pos.z});
    }
    if (lz == 0) {
        mark({pos.x, pos.y, pos.z - 1});
    }
    if (lz == edge) {
        mark({pos.x, pos.y, pos.z + 1});
    }
}

} // namespace mc
