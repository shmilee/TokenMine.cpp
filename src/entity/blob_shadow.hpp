// Blob shadow geometry (V2-6): the flat quad under each mob (and the
// player, in third person) — the "no blob shadow" documented deviation
// consumed. Pure geometry: the render (Game::drawMobShadows) scales a
// unit quad to blobShadowSide(width) at blobShadowCenter(position,
// supportTop).
//
// The shadow is GROUND-PROJECTED (the v3.53 follow-up, the user field
// report 12-14: "the shadows stick to the FEET, not the GROUND —
// that is weird"): the caller scans straight DOWN from the entity's
// feet for the first solid-or-fluid top face within
// kShadowProjectDepth and passes it as supportTop; the quad sits
// there. A resting entity's supporting face = the old floor(feet)+lift
// value bit-identically; an AIRBORNE one (a jump, a fall, the
// creative flight, the perched dragon) keeps its shadow on the ground
// below — the Minecraft blob's ray read. (The pre-fix comment claimed
// the mid-air top-of-the-cell-below form was "the Minecraft blob look";
// it was not — MC projects the shadow to the ground.) No ground within
// the depth (the void, a deep shaft) = no shadow at all (the caller
// skips the quad — the MC fade's read, the named bound).
#pragma once

#include <cmath>

#include "core/math/vec3.hpp"

namespace mc {

// The shadow quad's side as a multiple of the entity's model width
// (1.0 = the body's own footprint; the V2-6 1.5x MC-blob look was
// shrunk in v3.12.0 — the wider quad straddled the cliff edge at the
// moment of the fall (the physics falls at the AABB's center of mass,
// MC-twin) and read as if the shadow supported the mob; user field
// report, the physics was verified AABB-only by probe).
inline constexpr float kMobShadowSideScale = 1.0f;
// The lift of the quad above the supporting face (blocks): at exact
// rest the quad would coincide with the block's top face and z-fight it
// under the LESS depth test; 0.01 keeps it visually on the face
// (sub-pixel at every view distance the quad is visible at).
inline constexpr float kMobShadowLift = 0.01f;
// The shadow's black translucency (the MC blob alpha, ~0.3).
inline constexpr float kMobShadowAlpha = 0.3f;
// The ground projection's downward depth (blocks, inclusive): the
// shadow ray scans at most this many cells below the feet' cell.
// Deeper (the End's void outside the platform, a shaft) = no ground
// = no shadow (the void's shadow floating at foot level was the user
// report's visible face; the MC fade's named bound).
inline constexpr int kShadowProjectDepth = 16;

// The quad's center: under the entity's bottom-center (feet), at the
// GROUND-PROJECTED supporting top + kMobShadowLift (see the file head
// for the projection's contract and the rest-case bit identity).
inline Vec3 blobShadowCenter(const Vec3& pos, float supportTop) {
    return {pos.x, supportTop + kMobShadowLift, pos.z};
}

// The quad's side (blocks) for an entity model of `width`.
inline float blobShadowSide(float width) {
    return width * kMobShadowSideScale;
}

} // namespace mc
