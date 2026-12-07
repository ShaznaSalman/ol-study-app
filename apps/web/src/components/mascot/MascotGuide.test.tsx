// @vitest-environment jsdom
import { act, cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { I18nProvider } from "@/i18n/provider";
import { MASCOTS } from "@/lib/mascots";
import { MascotGuide, type MascotCue } from "./MascotGuide";

const play = vi.fn();
vi.mock("@/lib/sfx", async (orig) => ({ ...(await orig<typeof import("@/lib/sfx")>()), play: (...a: unknown[]) => play(...a) }));

const renderGuide = (cue: MascotCue | null = null) =>
  render(<I18nProvider locale="en"><MascotGuide mascot={MASCOTS.kemi} cue={cue} /></I18nProvider>);

beforeEach(() => { play.mockReset(); localStorage.clear(); vi.useFakeTimers(); });
afterEach(() => { cleanup(); vi.useRealTimers(); });

describe("MascotGuide", () => {
  it("plays a cue's animation, line and sound, then goes back to idle", () => {
    renderGuide({ key: 1, anim: "correct", say: "Nice one!", sound: "correct" });
    const guide = screen.getByTestId("mascot");
    expect(guide.dataset.anim).toBe("correct");
    expect(play).toHaveBeenCalledWith("correct");
    for (let i = 0; i < 12; i++) act(() => { vi.advanceTimersByTime(250); });
    expect(guide.textContent).toContain("Nice one!");
    expect(guide.dataset.anim).toBe("idle");
  });

  it("reacts to a tap with a line, a sound and an announcement", () => {
    renderGuide();
    fireEvent.click(screen.getByRole("button", { name: /Kemi, your Chemistry guide/ }));
    expect(play).toHaveBeenCalledWith("poke");
    expect(screen.getByText(/^Kemi: /).textContent).toMatch(/bond|Goggles|equation/);
    expect(screen.getByTestId("mascot").dataset.anim).not.toBe("idle");
  });

  it("has a companion who answers a tap in its own voice", () => {
    renderGuide();
    expect(screen.getByTestId("companion").dataset.companion).toBe("jelly");
    fireEvent.click(screen.getByRole("button", { name: /Jelly, Kemi's companion/ }));
    expect(play).toHaveBeenCalledWith("bloop");
    expect(screen.getByText(/^Jelly: /).textContent).toMatch(/Bloop/);
  });

  it("turns game sounds off and remembers it", () => {
    renderGuide();
    const toggle = screen.getByRole("switch", { name: "Game sounds" });
    expect(toggle.getAttribute("aria-checked")).toBe("true");
    fireEvent.click(toggle);
    expect(toggle.getAttribute("aria-checked")).toBe("false");
    expect(localStorage.getItem("ol.sfx")).toBe("off");
  });
});
