// Window + OpenGL context management (SDL3 + GLEW).
//
// This class owns the SDL video subsystem lifecycle and the GL 3.3 core
// context. Game code must not call SDL or GL directly; it goes through the
// Renderer (Phase 1) which is the only GL consumer.
//
// SDL types are forward-declared so this header does not drag SDL headers
// into the rest of the codebase (and so GLEW can be included first in the
// implementation file without macro clashes).
#pragma once

#include <string>

#include "core/config.hpp"
#include "core/error.hpp"

struct SDL_Window;
struct SDL_GLContextState;

namespace mc {

class Window {
public:
    Window() = default;
    ~Window();
    Window(const Window&) = delete;
    Window& operator=(const Window&) = delete;

    // Create window + GL 3.3 core context. Initializes the SDL video
    // subsystem (SDL_Init is owned here).
    Result<void> init(const Config& config);

    // Destroy context, window, and quit SDL. Safe to call once after init.
    void shutdown();

    // Hide cursor and deliver relative mouse motion (first-person look).
    // Event delivery itself is owned by Input (single consumer of the SDL
    // event queue); Window only manages context, swap and mode.
    void setRelativeMouseMode(bool enabled);
    bool relativeMouseMode() const;
    // The runtime's swap-interval's override (the demo's speed > 1's
    // hot loop's the pacing-only's face — the sim's untouched): the
    // config's m_vsync's value's preserved (vsyncConfig's = the
    // restore's twin).
    void setSwapInterval(bool on);
    bool vsyncConfig() const { return m_vsync; }

    // V3-26: the probe's window visibility (the --probe run's face). The
    // render-off replay needs the GL CONTEXT (the assets, the shaders and
    // the chunk mesh uploads live in buildScene) but shows no pixels, so
    // the window is hidden: an authoring-loop run neither covers the
    // desktop nor grabs the pointer's area. A pure window-manager call —
    // the SDL event pump and the Input's state are untouched, so the
    // simulation is bit-identical with the window shown or hidden.
    void setVisible(bool visible);

    // V3-11b: the typed-text delivery (the creative search's input).
    // SDL3's text input is DISABLED by default — enabling it only while
    // the creative panel needs it is the no-input run's
    // structural-immunity root (a no-input run never starts it, so no
    // TEXT_INPUT event can exist there).
    void setTextInputEnabled(bool enabled);
    bool textInputEnabled() const;

    void swapBuffers();
    void setTitle(const std::string& title);

    // Current DRAWABLE size in pixels (live: queries SDL on every call,
    // so a user resize is picked up on the next frame — the viewport,
    // projection aspect, UI layout and screenshots all follow the window).
    // The initial (config) size is returned until the window exists.
    int width() const;
    int height() const;
    // V3-12b: the CONFIG-requested geometry (the net's window-parity
    // handshake's value — the live size is the WM's, a tile-race in
    // the headless gate; the requested size is the two machines'
    // config contract, the R8's deterministic face).
    int requestedWidth() const { return m_width; }
    int requestedHeight() const { return m_height; }

    // Current LOGICAL size (SDL_GetWindowSize). Equals width()/height()
    // at dppx 1; on a HiDPI-scaled display it is the unscaled size while
    // width()/height() (SDL_GetWindowSizeInPixels) are the drawable
    // pixels. SDL mouse event coordinates are in this logical space, so
    // the UI hit tests derive from it (Game::uiSize/uiMouse, Phase 34).
    int logicalWidth() const;
    int logicalHeight() const;

    // Opaque handle for the Renderer (Phase 1).
    const SDL_Window* nativeHandle() const { return m_window; }

private:
    SDL_Window* m_window = nullptr;
    SDL_GLContextState* m_glContext = nullptr;
    int m_width = 0;
    int m_height = 0;
    std::string m_title;
    bool m_vsync = true;
    bool m_sdlActive = false;
    // V3-26: the probe's hidden-window face (set by setVisible; suppresses
    // the pointer grab too - see setRelativeMouseMode).
    bool m_hidden = false;
    // V3-11b: the typed-text delivery state (mirrors the SDL side —
    // setTextInputEnabled is a no-op when the flag is unchanged).
    bool m_textInputEnabled = false;
};

} // namespace mc
