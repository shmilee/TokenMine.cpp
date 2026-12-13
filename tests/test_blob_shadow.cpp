// V2-6 blob shadow geometry: the flat quad's placement + size (a pure
// function of the entity's position + model width) — the "no blob
// shadow" documented deviation consumed.
#include <gtest/gtest.h>

#include "entity/blob_shadow.hpp"

using namespace mc;

TEST(BlobShadowTest, CenterIsGroundProjectedSupportTop) {
    // The v3.53 follow-up (the user field report 12-14): the quad sits
    // at the CALLER-PROJECTED supporting top (the first solid-or-fluid
    // face at or below the feet, kShadowProjectDepth's bound) + the
    // z-fight lift — the MC blob's ray read. The x/z track the entity's
    // feet exactly (the shadow follows horizontally, stays ON the
    // ground vertically).
    // Resting on a block surface (integer feet y = 5.0, the top of
    // block 4): the supporting face is 5.0 — the pre-fix value.
    const Vec3 c = blobShadowCenter({1.2f, 5.0f, -3.4f}, 5.0f);
    EXPECT_FLOAT_EQ(1.2f, c.x);
    EXPECT_FLOAT_EQ(5.0f + kMobShadowLift, c.y);
    EXPECT_FLOAT_EQ(-3.4f, c.z);
    // Airborne (a jump, feet at 6.7, the ground still at 5.0): the
    // shadow stays ON the ground (5.01), it does NOT ride the feet
    // (6.01 — the old floor(feet)+lift form the user reported as
    // "sticks to the feet").
    const Vec3 m = blobShadowCenter({1.2f, 6.7f, -3.4f}, 5.0f);
    EXPECT_FLOAT_EQ(5.0f + kMobShadowLift, m.y);
    EXPECT_FLOAT_EQ(1.2f, m.x);
    EXPECT_FLOAT_EQ(-3.4f, m.z);
    // A negative supporting top (the nether's lava sea, the end's
    // platform): the lift is relative, the floor's convention is the
    // caller's.
    const Vec3 n = blobShadowCenter({-0.5f, -1.3f, 0.25f}, -2.0f);
    EXPECT_FLOAT_EQ(-2.0f + kMobShadowLift, n.y);
}

TEST(BlobShadowTest, SideScalesWithWidth) {
    // Pinned (v3.12.0): the quad's side = 1.0 x the entity's model
    // width (the body's own footprint — the 1.5x scale's edge
    // overhang read as shadow-support at cliff edges, the user field
    // report; the physics stays the AABB's center-of-mass rule).
    EXPECT_FLOAT_EQ(0.6f, blobShadowSide(0.6f)); // a mob (width 0.6)
    EXPECT_FLOAT_EQ(1.0f, blobShadowSide(1.0f)); // the player (width 1.0)
    EXPECT_FLOAT_EQ(0.5f, blobShadowSide(0.5f));
    EXPECT_FLOAT_EQ(blobShadowSide(0.6f) * 2.0f,
                    blobShadowSide(1.2f)); // linear in width
}

TEST(BlobShadowTest, ConstantsPinned) {
    EXPECT_FLOAT_EQ(1.0f, kMobShadowSideScale);
    EXPECT_FLOAT_EQ(0.01f, kMobShadowLift);
    EXPECT_FLOAT_EQ(0.3f, kMobShadowAlpha);
    EXPECT_EQ(16, kShadowProjectDepth); // the ground ray's named bound
}
