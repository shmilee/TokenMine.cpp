// Phase 15 UI tests: the F3 debug overlay line formatting (a pure
// function of a state snapshot).
#include <gtest/gtest.h>

#include "ui/debug_overlay.hpp"

using namespace mc;

TEST(DebugOverlayTest, LinesFormat) {
    DebugInfo info;
    info.fps = 60;
    info.frame = 1234;
    info.drawCalls = 45;
    info.vertices = 987654;
    info.chunks = 2312;
    info.posX = 0.5;
    info.posY = 54.0;
    info.posZ = -34.7;
    info.yaw = 0.0;
    info.pitch = -0.25;
    info.columnX = 0;
    info.columnZ = -3;
    info.seed = 123456789;
    info.timeOfDay = 0.333;
    info.dayFactor = 1.0;
    info.pointerLocked = true;
    info.streamRadius = 8;
    info.particles = 7;
    info.entities = 3;
    info.health = 17.0;
    info.maxHealth = 20.0;
    info.absorption = 4.0;
    info.armorPoints = 10;
    info.oxygen = 132;
    info.hunger = 14.0;
    info.maxHunger = 20.0;
    info.difficulty = "hard";
    const auto lines = debugOverlayLines(info);
    // V3-1 Phase B: 19 -> 20 (the dimension line); V3-10d2: 20 -> 21
    // (the dragon line — the F3's last line, the boss's session-state
    // readout).
    ASSERT_EQ(lines.size(), 22u);
    // Pinned literal (deliberately NOT the TM_VERSION macro): a version
    // bump must force a conscious update of this pin.
    EXPECT_EQ(lines[0], "TokenMine.cpp v3.53.0"); // the banner's re-pin's
    EXPECT_EQ(lines[1], "60 FPS | frame 1234");
    EXPECT_EQ(lines[2], "chunks 2312 | draws 45 | verts 987654");
    EXPECT_EQ(lines[3], "pos 0.50, 54.00, -34.70  yaw 0.00  pitch -0.25");
    EXPECT_EQ(lines[4], "col (0, -3)  seed 123456789");
    EXPECT_EQ(lines[5], "time 0.333  day 1.00  locked");
    EXPECT_EQ(lines[6], "streaming idle  pending 0  radius 8");
    EXPECT_EQ(lines[7], "inventory closed  particles 7  entities 3");
    EXPECT_EQ(lines[8], "health 17.0 / 20.0  absorption 4.0  armor 10");
    // SURV-2: the oxygen line (the air units left).
    EXPECT_EQ(lines[9], "oxygen 132");
    EXPECT_EQ(lines[10], "hunger 14 / 20");
    // SURV-3: the held item line (the damage-less baseline state).
    EXPECT_EQ(lines[11], "held (none)");
    EXPECT_EQ(lines[12], "difficulty hard");
    // Phase 46: no active effects -> the baseline "(none)" line.
    EXPECT_EQ(lines[13], "effects (none)");
    // PRE-12 (the SURV-7 display boundary): no stats -> the baseline
    // "(none)" line.
    EXPECT_EQ(lines[14], "stats (none)");
    // UX-7: the tutorial line — a unit-test DebugInfo with no tutorial
    // data renders the baseline "(none)".
    EXPECT_EQ(lines[15], "tutorial (none)");
    // V2-4: the weather line — a unit-test DebugInfo with no weather
    // data renders the baseline "(none)".
    EXPECT_EQ(lines[16], "weather (none)");
    // V2-19: the camera line — a unit-test DebugInfo with no camera
    // data renders the baseline "(none)".
    EXPECT_EQ(lines[17], "cam (none)");
    // V3-8: the gamepad line — a unit-test DebugInfo with no gamepad
    // connection renders the baseline "gamepad: none".
    EXPECT_EQ(lines[18], "gamepad: none");
    // V3-1 Phase B: the dimension line — a unit-test DebugInfo with no
    // dimension filled renders the baseline "overworld" (the no-nether
    // session's value).
    EXPECT_EQ(lines[19], "dimension overworld");
    // V3-10d2: the dragon line — a unit-test DebugInfo with no dragon
    // data renders the baseline "(none)" (the no-End session's value).
    EXPECT_EQ(lines[20], "dragon (none)");
    // V3-12c1: the players line — the no-net baseline "solo".
    EXPECT_EQ(lines[21], "players solo");
}

TEST(DebugOverlayTest, CamLine) {
    // V2-19: the camera line — the mode + the third-person orbit
    // distance (the wheel-zoom readout, one decimal: the kZoomStep 0.5
    // grid) + the fly marker (the double-tap Space toggle).
    DebugInfo none;
    EXPECT_EQ(debugOverlayLines(none).size(), 22u); // V3-10d2 +dragon line
    EXPECT_EQ(debugOverlayLines(none)[17], "cam (none)");
    DebugInfo back;
    back.camMode = "ThirdBack";
    back.camDistance = 4.0;
    EXPECT_EQ(debugOverlayLines(back)[17], "cam ThirdBack D 4.0");
    DebugInfo front;
    front.camMode = "ThirdFront";
    front.camDistance = 6.5;
    front.flying = true;
    EXPECT_EQ(debugOverlayLines(front)[17], "cam ThirdFront D 6.5  flying");
}

TEST(DebugOverlayTest, GamepadLine) {
    // V3-8: the gamepad line (the F3 stays English — the developer-tool
    // discipline): "gamepad: none" when no gamepad is connected,
    // "gamepad: <name>" otherwise (the SDL device name; "unknown" when
    // SDL has no mapping for the device).
    DebugInfo none;
    EXPECT_EQ(debugOverlayLines(none).size(), 22u); // V3-10d2 +dragon line
    EXPECT_EQ(debugOverlayLines(none)[18], "gamepad: none");
    DebugInfo xbox;
    xbox.gamepadConnected = true;
    xbox.gamepadName = "Xbox 360 Controller";
    EXPECT_EQ(debugOverlayLines(xbox)[18], "gamepad: Xbox 360 Controller");
    DebugInfo unknown;
    unknown.gamepadConnected = true;
    unknown.gamepadName = "unknown";
    EXPECT_EQ(debugOverlayLines(unknown)[18], "gamepad: unknown");
    // Not connected = the name field is ignored (the "none" form wins).
    DebugInfo stale;
    stale.gamepadName = "Xbox 360 Controller";
    EXPECT_EQ(debugOverlayLines(stale)[18], "gamepad: none");
}

TEST(DebugOverlayTest, TutorialLine) {
    // UX-7 / V2-3: the game fills info.tutorial with the F3's English
    // readout — "off" when disabled, "done" when finished/skipped, the
    // in-progress shape "<series+1>/<total> <id> <progress>/<count>"
    // (the format the game's F3 fill produces, e.g. "2/3 seed 0/1"),
    // "(none)" for a unit-test DebugInfo with no data filled.
    DebugInfo inProgress;
    inProgress.tutorial = "2/3 seed 0/1";
    EXPECT_EQ(debugOverlayLines(inProgress)[15], "tutorial 2/3 seed 0/1");
    DebugInfo done;
    done.tutorial = "done";
    EXPECT_EQ(debugOverlayLines(done)[15], "tutorial done");
    DebugInfo off;
    off.tutorial = "off";
    EXPECT_EQ(debugOverlayLines(off)[15], "tutorial off");
}

TEST(DebugOverlayTest, WeatherLine) {
    // V2-4: the game fills info.weather with the machine's current
    // segment (the F3 stays English — the developer-tool discipline):
    // "clear" / "rain", "(none)" for a unit-test DebugInfo with no data
    // filled (render.weather off = the machine never runs, so the game
    // fills "clear" there too).
    DebugInfo rain;
    rain.weather = "rain";
    EXPECT_EQ(debugOverlayLines(rain)[16], "weather rain");
    DebugInfo clear;
    clear.weather = "clear";
    EXPECT_EQ(debugOverlayLines(clear)[16], "weather clear");
    DebugInfo none;
    EXPECT_EQ(debugOverlayLines(none)[16], "weather (none)");
}

TEST(DebugOverlayTest, HeldItemLineWithDurability) {
    // SURV-3: the held item carries its durability readout (d/max) —
    // the game fills the name + value; an empty hand / unset renders
    // "(none)".
    DebugInfo info;
    info.heldItem = "iron_pickaxe 238.0/250";
    const auto lines = debugOverlayLines(info);
    EXPECT_EQ(lines[11], "held iron_pickaxe 238.0/250");
    DebugInfo empty;
    EXPECT_EQ(debugOverlayLines(empty)[11], "held (none)");
}

TEST(DebugOverlayTest, ActiveEffectsLine) {
    // Phase 46: the active status effects render as "name 12.3s; ..."
    // (application order, one decimal place). PRE-12 (the SURV-6 display
    // boundary): the game fills in the amplifier roman (tier 0 = "I").
    DebugInfo info;
    info.effects = "poison I 12.3s; resistance II 4.5s";
    const auto lines = debugOverlayLines(info);
    EXPECT_EQ(lines[13], "effects poison I 12.3s; resistance II 4.5s");
    EXPECT_EQ(lines[14], "stats (none)");
}

TEST(DebugOverlayTest, StatsLine) {
    // PRE-12 (the SURV-7 display boundary): the stats render in key
    // order, "name N", joined by " | ".
    DebugInfo info;
    info.stats = {
        {"deathCount", 1},
        {"kill.chicken", 3},
        {"kill.sheep", 2},
    };
    const auto lines = debugOverlayLines(info);
    EXPECT_EQ(lines[14],
              "stats deathCount 1 | kill.chicken 3 | kill.sheep 2");
    // A single entry has no separator.
    DebugInfo one;
    one.stats = {{"kill.spider", 7}};
    EXPECT_EQ(debugOverlayLines(one)[14], "stats kill.spider 7");
}

TEST(DebugOverlayTest, EffectTierRoman) {
    // PRE-12: tier 0 = "I" (the MC amplifier convention), 1 = "II",
    // 2 = "III"; out-of-range clamps (defensive, saves are validated).
    EXPECT_STREQ(effectTierRoman(0), "I");
    EXPECT_STREQ(effectTierRoman(1), "II");
    EXPECT_STREQ(effectTierRoman(2), "III");
    EXPECT_STREQ(effectTierRoman(-1), "I");
    EXPECT_STREQ(effectTierRoman(5), "III");
}

TEST(DebugOverlayTest, EngagedStreamingAndOpenInventory) {
    DebugInfo info;
    info.streamingEngaged = true;
    info.streamPending = 3;
    info.inventoryOpen = true;
    info.pointerLocked = false;
    info.particles = 256;
    info.entities = 2;
    const auto lines = debugOverlayLines(info);
    EXPECT_EQ(lines[5], "time 0.000  day 0.00  free");
    EXPECT_EQ(lines[6], "streaming engaged  pending 3  radius 0");
    EXPECT_EQ(lines[7], "inventory open  particles 256  entities 2");
}

TEST(DebugOverlayTest, DimensionLine) {
    // V3-1 Phase B: the dimension line (the 19 -> 20 pin): "dimension
    // overworld" (the default — a unit-test DebugInfo with no
    // dimension filled, the no-nether session's value) / "dimension
    // nether" (the player is in the nether).
    DebugInfo none;
    EXPECT_EQ(debugOverlayLines(none)[19], "dimension overworld");
    DebugInfo nether;
    nether.dimension = "nether";
    EXPECT_EQ(debugOverlayLines(nether)[19], "dimension nether");
}

TEST(DebugOverlayTest, DragonLine) {
    // V3-10d2: the dragon line (the F3's 20 -> 21 pin — the boss's
    // session-state readout, the F3's English discipline): "(none)"
    // baseline for the no-End session / a unit-test DebugInfo with no
    // data, the state words for the filled values.
    DebugInfo none;
    EXPECT_EQ(debugOverlayLines(none)[20], "dragon (none)");
    for (const char* st :
         {"orbit", "strafe", "perch", "spawn 60f", "ascend 12/240",
          "summon 45f", "egg", "egg respawn 3210f", "none"}) {
        DebugInfo d;
        d.dragon = st;
        EXPECT_EQ(debugOverlayLines(d)[20], std::string("dragon ") + st)
            << st;
    }
}
