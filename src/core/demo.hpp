// V3-9 (v3.11.0): the demo replay / record / author kernel — the 3.x
// matrix's closing item.
//
// A demo file (.dmo) is {the TM_VERSION fingerprint + the world start
// (a fresh seed | a save-slot reference, NOT embedded) + the frame dt
// sequence + the input event stream}, gzip-packed in the V3-7
// DETERMINISTIC container (the save's exact container: kGzipHeader +
// raw deflate level kSaveGzipLevel + the CRC32 / ISIZE trailer — the
// load side is the same strict decode). The demo family is INDEPENDENT
// of the save family: zero format (the save's schema-30 is untouched),
// assets/demos/ (the shipped example, committed) + data/demos/ (the
// user's records / authors, git-ignored like data/saves/).
//
// The injection kernel is the Input's public event entry points
// (handle* — the same closure pump()'s SDL events and the unit tests
// use): the REPLAY injects a frame's events into the player's Input in
// file order (the demo's dts are the ONLY time source — the wall clock
// only paces the rendering); the RECORD taps at the Input boundary
// (record-first-then-inject, a zero-side-effect observer); the AUTHOR
// expands a JSON action timeline into the event stream + the fixed
// 1/60 dts (wall-clock-free = fully frame-locked determinism — the
// shipped example's first-play x2 byte-identity acceptance).
//
// The audience channel (the replay's SDL consumer, Game's m_
// audienceInput) is a separate Input instance: its events reach ONLY
// the camera + playback-control layer (the whitelist — orbit /
// speed / pause / view mode; the player's Input is demo-fed only).
#pragma once

#include <cstdint>
#include <filesystem>
#include <functional>
#include <string>
#include <vector>

#include "core/error.hpp"
#include "core/input.hpp"
#include "core/json.hpp"

namespace mc {

// The recorded build's string (TM_VERSION at record / author time) —
// INFORMATIONAL only (the replay log line / the end panel's
// "recorded with …"): the replay-admissibility gate is the SIM
// version below, not the build string (v3.13.0 user ruling: the
// build-string fingerprint was a proxy for "the simulation is
// identical" and any core bump — even a render-constant-only release
// like v3.12.0's shadow scale — killed every recorded demo).
inline constexpr const char* kDemoFileVersion = TM_VERSION;

// The demo's SIMULATION-semantics version (the replay-admissibility
// gate — the demo family's own number, independent of TM_VERSION):
// BUMP ONLY when a frame-locked SIMULATION semantics changes (the
// update loop / physics / AI / fluid / spawn / input routing / the
// demo pacing). Pure render / UI / audio / content-data (JSON) /
// docs releases do NOT bump = the demo stays replayable across them
// (the "compatible when it should be" half). The "reject when it
// should be" half is enforced by the CANARY: the shipped demos are
// replayed in every gate (savenorm EXACT vs the reference tree) — a
// core change that alters the simulation breaks the canary = bump
// here + re-author the timelines (byte-reproducible, PITS 393).
// Legacy files (the pre-v3.13.0 `version`-only schema) map to sim 1
// (sound: the old strict gate proved record-build == replay-build,
// hence sim-identical lineage).
//
// Bump history: 1 = the V3-9..V3-13 era (the sim gate's introduction).
// 2 (v3.14.0, V3-8b) = the gamepad's INPUT-SEMANTICS change: B/EAST
// sprint -> the dedicated flight toggle, L3 -> crouch, the RT trigger
// -> sprint — a recorded gamepad event replays through the CURRENT
// interpretation, so a sim-1 demo carrying L3/RT/B events would
// silently behave differently = the bump (the discipline's "input
// routing" clause, first real instance).
// 3 (v3.53.0, PITS 490) = the WORLDGEN change: the no-caves-under-
// the-sea guard (height < seaLevel -> never carved) — a fresh world's
// baked fluid/terrain state differs (the submarine cave system's the
// removed's), so a sim-2 demo replaying into a sim-3 world hits a
// different fluid journal = the bump (the worldgen = the sim face's
// the twin's the V3-10a precedent's).
inline constexpr int kDemoSimVersion = 3;

// The demo dt's bound: the main loop's kMaxDt clamp (the same value —
// a recorded wall dt is already clamped by the loop, an author's 1/60
// is far below; the parse side's strict window is [0, 0.25]).
inline constexpr double kDemoMaxDt = 0.25;

// The author timeline's fixed dt (documented deviation 4: the author
// is wall-clock-free = fully frame-locked; 1/60 = the frame-locked
// systems' step, the run loop's nominal pace).
inline constexpr double kDemoAuthorDt = 1.0 / 60.0;

// V3-16a: the panel-click's CLOSED vocabularies (the author's name ->
// the id). The geometry-free addressing: the slot id names a cell in
// the panel (the layout's rect, the render's twin), the REPLAY's
// resolver maps it to the rect's center in the CURRENT window's
// geometry (uiScale / the fit factor included) — an authored guide
// plays at any ui.scale / window size, the pixel-absolute mouse_move's
// geometry dependence lifted. The id's slot space (per-panel; 0..35 =
// the player's inventory, every panel's shared face):
//   100..103  the inventory's 2x2 grid (model slots 0,1,3,4)
//   110       the inventory/table's craft output
//   120..122  the furnace's input / fuel / output
//   200..208  the table's 3x3 grid (row-major)
//   300..323  the creative's 6x4 cells
inline constexpr std::uint32_t kDemoPanelInventory = 0;
inline constexpr std::uint32_t kDemoPanelTable = 1;
inline constexpr std::uint32_t kDemoPanelFurnace = 2;
inline constexpr std::uint32_t kDemoPanelCreative = 3;
inline constexpr std::int16_t kDemoPanelButtonLeft = 0;
inline constexpr std::int16_t kDemoPanelButtonRight = 1;
inline constexpr std::int16_t kDemoPanelButtonShift = 2; // shift + left

// The panel's display name (the error/log's line — "inventory" /
// "table" / "furnace" / "creative").
std::string demoPanelName(std::uint32_t panel);
// The slot's display name (the inverse of authorPanelSlot — the
// error/log's line).
std::string demoPanelSlotName(std::uint32_t panel, std::int32_t slot);
// The author's name faces (the closed set — unknown = named reject).
Result<std::uint32_t> authorPanel(const std::string& name);
Result<std::int32_t> authorPanelSlot(std::uint32_t panel,
                                     const std::string& name);
Result<std::int16_t> authorPanelButton(const std::string& name);

// The replay's panel-click resolver (the game's face — the layout's
// rect + the synthetic click; the error's name when the requested
// panel is not open, the demo's break's loud line).
using PanelClickResolver = std::function<
    std::string(std::uint32_t panel, std::int32_t slot, std::int16_t button)>;

// The replay's speed ladder (the audience's wheel cycles 0.5 -> 1 ->
// 2; documented deviation 1: no 4x). 0.5x = frame HOLD (the demo frame
// renders twice, the second render-only — a frame-locked system must
// never be double-pushed, update(0) would advance it); 2x = the pacing
// interval halves (render frames stay 1:1 with demo frames). The
// speed NEVER touches the simulation (the dts are the time source).
inline constexpr double kDemoSpeedMin = 0.5;
inline constexpr double kDemoSpeedDefault = 1.0;
inline constexpr double kDemoSpeedMax = 6.0;
// The audience's wheel-ladder's closed set (0.5 -> 1 -> 2 -> 3 -> 4 -> 6
// -> 0.5; gate 247: the 3/4/6's rungs's = the N-bundle's pacing's the
// framesPerRender's below's).
inline constexpr double kDemoSpeedRungs[6] = {0.5, 1.0, 2.0, 3.0, 4.0, 6.0};
inline constexpr int kDemoSpeedRungCount = 6;
// The N-bundle's pacing (gate 247): the integer's speed's {3, 4, 6}'s =
// N's sim frames's per's render frame's (the render-bound's machine's the
// 11.5fps's the 6x's ~69-sim-fps's the wall clock's halved's quad's the
// twin's; the sim's per-frame's dt's the dmo's verbatim's the save's the
// 1x's byte-level's twin's the probe's gate's enforces's). 0.5/1/2 = the
// 1-frame's cycle's the bit-level's unchanged's (the 2x's = the hot
// loop's the vsync-off's the existing's clause's).
inline int demoFramesPerRender(double speed) {
    return (speed == 3.0 || speed == 4.0 || speed == 6.0)
               ? static_cast<int>(speed)
               : 1;
}
// The audience's wheel's gesture's debounce (gate 247: the trackpad's
// multi-finger's swipe's the 3-10 wheel's burst's the 1-2 sim frames's —
// the whole's gesture's = 1 step): the min's sim-frame's gap between two
// ACCEPTED speed steps (~150ms at the 60fps's nominal). The sim-frame's
// basis (the gate-242's double-click's window's twin's discipline — the
// wall clock's NEVER's).
inline constexpr int kDemoWheelStepMinGap = 9;
inline bool demoWheelStepAllowed(int frame, int lastStepFrame) {
    return frame - lastStepFrame >= kDemoWheelStepMinGap;
}

// The replay's SYNTHETIC gamepad device's which (SDL ids are 1-based):
// a demo's gamepad events reach the player's Input through the
// handleGamepad* entry points — the exact closure the pump() uses;
// the player's Input has no real device on the replay machine, so the
// replay's start "connects" this one (the handlers' not-connected
// guard opens, the source-bit semantics are the record side's). The
// audience's Input is a separate instance (its real device, if any,
// never collides — the single-gamepad model is per-instance).
inline constexpr std::uint32_t kDemoSyntheticGamepadWhich = 1;

// The audience orbit's look speed (radians / pixel, the player's
// default mouse_sensitivity — the audience's mouse + the gamepad's
// RIGHT stick drive the orbit on the same pixels-equivalent scale the
// player's look uses).
inline constexpr float kAudienceOrbitSensitivity = 0.0025f;
// The audience orbit's pitch clamp (the player's range, ~89 deg —
// Player::kMaxPitch is private; the render-only offset must never flip
// the view over).
inline constexpr float kAudienceOrbitMaxPitch = 1.5533f;
// The audience orbit's gamepad LEFT-stick step (radians / frame while
// a digitized direction holds — the Input exposes the digitized state,
// not the analog deflection; the v1 coarse step, the documented
// limitation).
inline constexpr float kAudienceStickOrbitStep = 0.03f;
// The replay's paused / finished-observation render pace (~60 fps —
// the wall-clock-only pacing; the simulation is frozen there).
inline constexpr int kDemoIdleRenderDelayMs = 16;
// The pacing's time unit (the demo's µs scale — the int64 drift guard's
// divisor and the dt->µs conversion).
inline constexpr double kDemoUsPerSecond = 1000000.0;
// The pacing's MINIMUM wait (seconds): below this the sub-2ms delay is
// busy-spin noise (the wall clock's jitter exceeds it), so the wait is
// skipped — the simulation is never affected (the pacing only paces the
// render).
inline constexpr double kDemoMinPacingWaitSeconds = 0.002;

// The demo file's world start point (documented deviation 6: a
// REFERENCE, not an embed — a fresh seed = the --new --seed S worldgen
// (the same deterministic generation); a save slot = the slot's state
// is the start point (a deleted slot = the named reject "save slot
// not found"; a slot MODIFIED between record and replay = the start
// point shifts with it — the documented boundary)).
// V3-16a: the SCENE start point = the committed guide asset
// assets/demos/scenes/<name>.json.gz (a deterministic save document the
// GUIDE demos reference: the prepared inventory / time / terrain the
// shipped content needs, the user's data/saves cannot carry). Read-
// only by construction (an asset, never the exit write's path) = the
// observation-only red line's structural root. V3-18: the .json.gz's
// extension (the save family's rename — the legacy .json still reads).
struct DemoWorldSpec {
    enum class Type { Fresh, Save, Scene } type = Type::Fresh;
    std::int64_t seed = 0; // Fresh only
    std::string slot;      // Save / Scene only (the --save charset)
    // V3-25: the demo's growth's pace factor — the Scene-form's
    // OPTIONAL `growth_speed` (1..8 strict); 1 = the world's own pace
    // (every other form / the absent key — the bit-level's belt).
    int growthSpeed = 1;
    // gate 247 (the user's 12-02 ruling: the demo's 2x default): the
    // playback's pace — the Scene-form's OPTIONAL `speed` (the
    // {0.5, 1, 2}'s the --demo-speed's ladder's twin closed vocabulary);
    // 1 = the nominal 60fps pace (absent = the bit-level belt — the old
    // dmo's verbatim form). Pacing-only: the speed NEVER touches the
    // simulation (the dts are the time source).
    double speed = kDemoSpeedDefault;
    // gate 250 (the river v2's night window's: the hostile spawn's
    // off-script's the death's the rv1's gate catch): the demo's MOB
    // SPAWN's pin — the Scene-form's OPTIONAL `mobs` (a strict bool):
    // present = the replay SESSION's mobs.enabled's override (the
    // config's INDEPENDENCE: the demo's determinism never rides the
    // user's config), absent = the session's config's value (the
    // bit-level belt — the old dmo's verbatim form). Session-scoped:
    // the spawn gate only (mobsEnabled's twin), the save's face is
    // untouched.
    bool mobsPresent = false;
    bool mobs = true;
    // gate 251 (the night v2's: the 18000-f's the night's the WAIT's the
    // dead-time's the 63-percent's the audit): the demo's DAY's LENGTH's
    // pin — the Scene-form's OPTIONAL `day_length` (a strict finite
    // seconds, the settings' page's 60..86400's twin bound): present =
    // the replay SESSION's world.day_length_seconds's override (the
    // night's window = the content's length — the "survive to the dawn's
    // the" the wait's the cut's the), absent = the config's value's
    // verbatim (the bit-level belt — the old dmo's unchanged).
    bool dayLengthPresent = false;
    double dayLength = 0.0;
    // The user's 12-11 machine report (the demo's 6x's the fly-out's
    // crossing's the pre-generated's the scene's the disk's = the
    // streaming's engage's the config's view_distance's 80's the
    // radius-64's the 12853-column's the fill's the 36x's fps's
    // collapse's the pacing's no-catch-up's drift's): the demo's VIEW's
    // DISTANCE's pin — the Scene-form's OPTIONAL `view_distance` (a
    // strict int, the settings' page's 4..64's the kStreamCapRadius's
    // twin closed bound): present = the replay SESSION's
    // world.view_distance's override (the streaming's radius + the
    // fog's fill clamp's the single source's — the tour's the disk's
    // crossing's the fill's capped to the content's extent's, the
    // fog's rim's follows's), absent = the config's value's verbatim
    // (the bit-level belt — the old's dmo's unchanged). Applied BEFORE
    // buildScene (the seed adoption's twin site): the streamRadius's
    // read is one-shot at the init's, the nether's / the End's twins'
    // copy it from the same config's face's.
    bool viewDistancePresent = false;
    int viewDistance = 8;
};

// One recorded / authored input event: the demo frame index (0-based,
// the SIMULATED frame the event feeds) + the raw InputEvent (the
// handler's arguments, the replay's faithfulness).
struct DemoEvent {
    int frame = 0;
    InputEvent event;
};

struct DemoFile {
    std::string recordedWith; // the record-time build string
                              // (informational; the gate is `sim`)
    int sim = 1;              // the record-time kDemoSimVersion (the
                              // replay-admissibility gate)
    DemoWorldSpec world;
    std::vector<double> dts;         // per demo frame (0-based)
    std::vector<DemoEvent> events;   // frame non-decreasing (enforced)
    bool hasGamepadEvents = false;   // the replay's synthetic-connect
                                     // decision (a parse-time scan)
};

// -- strict parse (the save discipline) ------------------------------------
//
// The payload JSON's parse. v3.13.0: TWO schemas — the new file
// {sim, recorded_with, world, dts, events} (sim = the record-time
// kDemoSimVersion, the replay-admissibility gate; recorded_with = the
// record-time build string, informational only) and the LEGACY file
// {version, world, dts, events} (pre-v3.13.0), which maps to sim := 1
// + recorded_with := version (the old strict gate proved record-build
// == replay-build, hence the lineage is sim-identical). Both
// `version` AND `sim` or `recorded_with` present = the named
// mixed-schema reject.
//
// The reject family (all named): missing key / unexpected key (the
// closed vocabulary — the top level is exactly {sim, recorded_with,
// world, dts, events} (new) or {version, world, dts, events}
// (legacy); the world exactly {type, seed} or {type, slot}; every
// event type its exact key set) / unknown event type / out-of-order
// frame / event frame out of range (>= dts.size(), the dangling frame)
// / negative dt / dt > kDemoMaxDt / non-integer frame / world double
// key (a fresh with a slot or vice versa) / fresh missing seed / save
// missing slot / invalid slot charset (the --save charset, the
// traversal guard).
Result<DemoFile> parseDemoJson(const Json& root);

// A .dmo's load: the bytes read (a missing file is named) + the gzip
// MAGIC PROBE (the demo family has no plaintext legacy — a non-gzip
// file is named "not a gzip demo") + the container's strict decode
// (the V3-7 gzipDecode: the pinned 10-byte header / the raw inflate /
// the CRC32+ISIZE trailer) + the payload's strict parse + the SIM
// version gate (a mismatch = "demo sim X != this build sim Y
// (recorded with Z) - the simulation semantics differ"; the
// `forceSimMismatch` escape — main's `--demo-force` — bypasses the
// gate only, the schema's strictness stays).
Result<DemoFile> loadDemoFile(const std::filesystem::path& path,
                              bool forceSimMismatch = false);

// The payload's serialize (the deterministic compact JSON: the
// alphabetical key order, the doubles' shortest round-trip, the
// integers' exact values — a re-parse of the output is field-identical
// to the input, the unit tests pin it).
std::string serializeDemoJson(const DemoFile& file);

// A .dmo's write (the V3-7 deterministic container — the same
// gzipEncode the save uses, the write-side single choke point — + the
// POSIX atomic write, the save's writeAtomicFile twin; the parent
// directory is created when missing, data/demos/ for records).
Result<void> writeDemoFile(const std::filesystem::path& path,
                           const DemoFile& file);

// The demo file NAME (the pause panel's line — the path's filename
// only; a pure function, the unit tests pin it).
std::string demoFileName(const std::string& path);

// The speed label (the "DEMO x1" badge + the panel's line — the
// ASCII 'x' stands for the multiplication sign: the font's glyph set
// carries no U+00D7, the documented substitution).
std::string demoSpeedLabel(double speed);

// The world spec's description (the log lines — "fresh seed 123456789"
// / "save slot 'x'" — a pure function).
std::string demoWorldDescription(const DemoWorldSpec& spec);

// ---------------------------------------------------------------------------
// V3-16a: the guide demo's INDEX data layer (the 11-07 ruling's four
// axes + the payload identifiers)
// ---------------------------------------------------------------------------
//
// assets/demos/index.json = {demos: [entry...]} — the tutorial page's
// (V3-17c) data: the two-level navigation category -> demo. The entry's
// closed key set is exactly {category, seq, mode, tags, file,
// length_frames}:
//   category      the chapter's id (the kDemoCategories' closed set —
//                 the 4+1 chapter ruling: day1/build/dimension/
//                 survival/coop; the display title is the table's twin)
//   seq           the within-category LEARNING order (1..n, contiguous —
//                 a gap or a duplicate is named)
//   mode          "solo" | "coop" — the HARD constraint (the tutorial
//                 page's context filter + the coop badge; NOT a
//                 navigation level, the ruling)
//   tags          the soft labels ([a-z0-9_], unique per entry; v1
//                 STORES only, never renders)
//   file          assets/demos/<file> (the .dmo; [a-z0-9_]+.dmo, unique)
//   length_frames the demo's dts count (the cross-check's pinned value)
//
// The INIT cross-check (fail-fast, every boot, the nether pool's
// tradition) verifies the shipped content end to end: the index's
// parse + every file's existence + every file's full strict load (the
// gzip container + the payload + the SIM gate — a stale sim's guide is
// named at init, the canary's twin) + the length's match + every
// scene-world's scene file's existence. A broken guide asset fails the
// boot LOUDLY instead of a mid-tutorial-page dead end.

// The chapter table (the closed category's vocabulary — the data's id
// + the tutorial page's display title, the single source).
struct DemoCategory {
    const char* id;
    const char* title;
};
inline constexpr DemoCategory kDemoCategories[] = {
    {"day1", "第一天基础"},
    {"build", "建造与大地"},
    {"dimension", "维度远征"},
    {"survival", "生存历险"},
    {"coop", "多人协作"},
};

struct DemoIndexEntry {
    std::string category;           // kDemoCategories' id
    int seq = 0;                    // the within-category order, 1..n
    std::string mode;               // "solo" | "coop"
    std::vector<std::string> tags;  // [a-z0-9_]+, unique
    std::string file;               // "<name>.dmo" (assets/demos/)
    int lengthFrames = 0;           // the dts' count (>= 1)
    // V3-20: the display's Chinese title (the menu's tier-2's + the
    // --list-demos's name face; ABSENT = the file's name fallback. The
    // init's cross-check's FONT SAFETY: every codepoint must be the
    // printable ASCII or a kCjkGlyphs' member — a missing glyph would
    // render the menu's '?' (the 17d's 戏's on-machine catch's
    // fail-fast's face).
    std::string title;
};

struct DemoIndex {
    std::vector<DemoIndexEntry> demos; // file order = the data's order
};

// The scene asset's path (the committed deterministic save document).
// V3-18: the scene's extension rides the save family's rename — the
// .json.gz first (the committed form), the legacy .json after (zero
// migration, the save slot's twin). The dir's default is the committed
// asset's location (the tests pass a scratch dir).
std::filesystem::path demoScenePath(const std::string& name);
// The scene's two-stage find (.json.gz first, the legacy .json after);
// empty = the scene asset is missing (the init cross-check's naming).
std::filesystem::path demoSceneReadPath(
    const std::string& name,
    const std::filesystem::path& dir = "assets/demos/scenes");

// gate 251: the scene's SEED peek — the asset's on-disk world seed
// (the demo's seed adoption's pure IO face: the gzip's magic probe's
// twin + the strict decode + the root's numeric 'seed'; every corrupt
// asset named). The tests pass a scratch path.
Result<std::int64_t> demoSceneSeed(const std::filesystem::path& path);

// The index's strict parse (the closed keys / the vocabularies / the
// charsets / the seq's contiguity / the uniqueness — every violation
// named).
Result<DemoIndex> parseDemoIndex(const Json& root);

// The cross-check over EXPLICIT directories (the unit test's face: the
// demosDir's files + the scenesDir's scenes; every violation named):
// each entry's file exists AND loads (the container + the payload +
// the SIM gate) AND its dts' count == length_frames AND a scene-
// world's scene file exists.
Result<void> checkDemoIndexDir(const DemoIndex& index,
                               const std::filesystem::path& demosDir,
                               const std::filesystem::path& scenesDir);

// The shipped face: read assets/demos/index.json (a missing index =
// named) + the strict parse + checkDemoIndexDir over the committed
// directories.
Result<DemoIndex> loadDemoIndexChecked();

// -- the injection kernel ---------------------------------------------------
//
// The REPLAY side: a frame's events -> the target Input's handle* (in
// FILE ORDER — the recorder captured them in that order, the
// simulation's faithfulness); the dt provider (the demo's time
// source); the pure playback decisions (the render count per demo
// frame at a speed, the wheel's speed cycle).
class DemoPlayer {
public:
    explicit DemoPlayer(const DemoFile& file);
    int frameCount() const { return static_cast<int>(m_file.dts.size()); }
    bool hasGamepadEvents() const { return m_file.hasGamepadEvents; }
    // gate 247: the world-spec's speed (the replay's initial value —
    // kDemoSpeedDefault = the absent's bit-level twin).
    double worldSpeed() const { return m_file.world.speed; }
    // The frame's events, injected in file order. A frame without
    // events = zero calls (the no-op is structural). frame outside
    // [0, frameCount) is a caller bug (asserts). The panelClick's
    // resolver (the V3-16a face — absent = the PanelClick event's
    // named problem string, the replay's loop's loud line).
    // V3-25: the hint's out-parameter (nullptr = the caller's the
    // hint's face absent — the script's / the record's call sites);
    // non-null and the frame carries a Hint event = *hint set to the
    // text (the presentation's line — the target's Input is untouched).
    std::string injectForFrame(int frame, Input& target,
                               const PanelClickResolver& panelClick =
                                   nullptr, std::string* hint = nullptr) const;
    // The frame's dt (the simulation's step — the frame-locked systems
    // advance per call, the real-dt systems per this value).
    double dtForFrame(int frame) const;
    // The renders per demo frame at the speed (0.5 -> 2: the second
    // render is render-only — no update, no m_frameCount; 1 / 2 -> 1:
    // the 2x's interval is the pacing's halved wall-clock distance,
    // the render frames stay 1:1 with demo frames).
    static int rendersPerFrame(double speed);
    // The wheel's speed cycle (0.5 -> 1 -> 2 -> 0.5; an off-ladder
    // value snaps FORWARD to the next rung — below the min = the min,
    // between rungs = the higher rung, above the max = the wrap; the
    // audience's switch is always a rung).
    static double nextSpeed(double current);

private:
    const DemoFile& m_file;
    // The frame -> event range [begin, end) (the parse-enforced
    // non-decreasing frames; the O(n) prefix build, the per-frame
    // inject is an O(events-of-frame) slice in file order).
    std::vector<int> m_frameBegin;
};

// The RECORD side: the tap observer (the Input's setEventTap closure)
// + the per-frame dt append. O(1) per frame (vector push_back,
// amortized — dt is 1 double per frame, the events are sparse). A
// record NEVER mutates the simulation (the tap fires before the
// state change; the recorder holds no Input state). The frame
// attribution is the main loop's m_frameCount at the tap moment (the
// SIMULATED frame the event feeds).
class DemoRecorder {
public:
    DemoRecorder(); // the version fingerprint at construction
    void setWorld(const DemoWorldSpec& world) { m_file.world = world; }
    // One tapped event for the frame currently being simulated.
    void tapEvent(const InputEvent& ev, int frame);
    // The just-simulated frame's dt (the main loop's clamped value —
    // the replay's dts carry it verbatim).
    void frame(double dt) { m_file.dts.push_back(dt); }
    // The record's QUIT path (the window close / the ESC exit): the
    // frame's pump ran (events tapped) but the frame was never
    // simulated (no dt appended) — those events are the un-simulated
    // tail, EXCLUDED from the recording (the replay reproduces the
    // simulated prefix exactly; the documented deviation: a quit
    // frame's input is not part of the demo). A no-op when no tail
    // exists (the normal frame-limit exit).
    void discardPendingFrame();
    int frameCount() const { return static_cast<int>(m_file.dts.size()); }
    bool hasEvents() const { return !m_file.events.empty(); }
    // The assembled file (world + dts + events + the version
    // fingerprint + the gamepad scan) — the epilogue's write.
    const DemoFile& file() const;

private:
    DemoFile m_file; // the version fingerprint is set at construction
};

// -- the author (the timeline entry) ----------------------------------------
//
// A JSON action timeline {world, actions} expands into the demo file:
// the actions' primitives (the key / mouse / wheel vocabulary — the
// gamepad is the RECORD's face, the author's v1 rejects it, the
// documented deviation) + the dts = kDemoAuthorDt x frames (the fixed
// step — no wall clock = fully frame-locked determinism; the first-
// play x2 byte-identity is the acceptance).
struct TimelineAction {
    enum class Type {
        KeyDown,
        KeyUp,
        Hold, // key_down at atFrame, key_up at untilFrame (untilFrame
              // = -1: held to the demo's end, no release event)
        MouseDown,
        MouseUp,
        MouseMove,
        Wheel,
        PanelClick, // V3-16a: the geometry-free panel click (the
                    // panel/slot/button names)
        Hint // V3-25: the demo's bottom's hint's line (the `key`
             // carries the text — the presentation's face only: the
             // replay renders it, the simulation never sees it; the
             // record's tap never produces it, the net's script
             // rejects it named)
    } type = Type::KeyDown;
    int atFrame = 0;
    std::string key;    // Key*: the author's key name (the closed set);
                        // Hint: the hint's text (the V3-20's title's
                        // font-safety's twin — glyph-safe, ≤ 24 cps)
    std::string panel;  // PanelClick: the panel's name
    std::string pslot;  // PanelClick: the slot's name
    int untilFrame = -1; // Hold only
    std::string button; // Mouse*: left / right / middle
    double dx = 0.0;    // MouseMove: the delta pixels
    double dy = 0.0;
    double x = 0.0;     // MouseMove: the ABSOLUTE position (the file's
    double y = 0.0;     //   mouse_move's x/y, optional — the panels'
                        //   click coordinates; 0 = the legacy delta-only
                        //   shape, the shipped demos' bit-identity)
    int ticks = 0;      // Wheel: the ticks
};

// A key name -> the SDL virtual keycode (the author's closed
// vocabulary — the physical keys the Input's mapKey knows; "shift" =
// the left shift, mapKey's quick-move convention; the numpad digits
// stay unmapped, the mapKey twin). Unknown = named reject.
Result<std::uint32_t> authorKeycode(const std::string& name);

// A button name -> the SDL button (left / right / middle). Unknown =
// named reject.
Result<std::int32_t> authorButton(const std::string& name);

// The actions' parse (strict: the closed action / key / button
// vocabularies, at_frame an integer >= 0, the hold's until_frame an
// integer > at_frame, the per-action key sets exact, a gamepad action
// = named reject (the record's face)).
Result<std::vector<TimelineAction>> parseTimelineActions(const Json& actions);

// The expansion (the pure function — the unit tests pin it): the
// dts = kDemoAuthorDt x frames, frames = max(all at_frame + 1, all
// until_frame + 1) (no action = 0 frames, the empty demo); the event
// order = (frame, action index, the hold's release = the same
// action's second half) — the deterministic total order the
// simulation's faithfulness needs.
DemoFile authorDemoFile(const DemoWorldSpec& world,
                        const std::vector<TimelineAction>& actions);

// The --demo-author headless path: the timeline JSON's read (strict
// top level: exactly {world, actions}) + the parse + the expansion +
// the .dmo's write. The output = the input path's extension swapped
// to .dmo (a.json -> a.dmo; no extension -> appended). The world spec
// is the timeline's (the file's start point — the CLI's --seed /
// --save / --new stay out of the author, main enforces it).
Result<std::filesystem::path> authorDemoFromFile(
    const std::filesystem::path& timelinePath);

// V3-12b: the --script's timeline parse (the authorDemoFromFile's
// no-write twin — the net session's deterministic input source, the
// demo kernel's fourth consumer). The world key is OPTIONAL (the
// net's WELCOME is the world spec's authority — a present spec rides
// along ignored, the shape's strictness keeps the file's one-file-
// one-purpose discipline).
Result<DemoFile> parseScriptTimeline(const std::filesystem::path& path);

} // namespace mc
