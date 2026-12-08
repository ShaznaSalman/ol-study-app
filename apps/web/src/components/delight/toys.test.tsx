// @vitest-environment jsdom
import { act, cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { starsFor } from "@/components/quiz/ResultCard";
import { I18nProvider } from "@/i18n/provider";
import { unlockedBadges } from "@/lib/achievements";
import { SECRET_EVENT, Secret } from "./Secret";
import { TapToy } from "./TapToy";

const play = vi.fn();
vi.mock("@/lib/sfx", async (orig) => ({ ...(await orig<typeof import("@/lib/sfx")>()), play: (...a: unknown[]) => play(...a) }));
vi.mock("@/app/(app)/practise/actions", () => ({ startQuiz: vi.fn() }));

const inApp = (ui: React.ReactNode) => render(<I18nProvider locale="en">{ui}</I18nProvider>);
const press = (...keys: string[]) => keys.forEach((key) => fireEvent.keyDown(window, { key }));
const CODE = ["ArrowUp", "ArrowUp", "ArrowDown", "ArrowDown", "ArrowLeft", "ArrowRight", "ArrowLeft", "ArrowRight", "b", "a"];

beforeEach(() => { play.mockReset(); localStorage.clear(); vi.useFakeTimers(); });
afterEach(() => { cleanup(); vi.useRealTimers(); });

describe("the secret code", () => {
  it("opens with the cheat code: jingle, banner, then the hidden badge", () => {
    inApp(<Secret />);
    press(...CODE);
    expect(play).toHaveBeenCalledWith("secret");
    expect(screen.getByTestId("secret").textContent).toContain("Secret found!");
    act(() => { vi.advanceTimersByTime(1300); });
    expect(unlockedBadges().secret_code).toBeTruthy();
    act(() => { vi.advanceTimersByTime(3000); });
    expect(screen.queryByTestId("secret")).toBeNull();
  });

  it("forgives an extra up at the start, but not a wrong key", () => {
    inApp(<Secret />);
    press("ArrowUp", ...CODE);
    expect(screen.getByTestId("secret")).toBeTruthy();
    cleanup();
    inApp(<Secret />);
    press(...CODE.slice(0, 5), "x", ...CODE.slice(5));
    expect(screen.queryByTestId("secret")).toBeNull();
  });
});

describe("TapToy", () => {
  it("bounces with a sound on each tap", () => {
    inApp(<TapToy label="My avatar">🙂</TapToy>);
    fireEvent.click(screen.getByRole("button", { name: "My avatar" }));
    expect(play).toHaveBeenCalledTimes(1);
    expect(document.querySelector(".toy-hop")).toBeTruthy();
  });

  it("opens the secret after enough quick taps", () => {
    const opened = vi.fn();
    window.addEventListener(SECRET_EVENT, opened);
    inApp(<TapToy label="My avatar" secretTaps={7}>🙂</TapToy>);
    const toy = screen.getByRole("button", { name: "My avatar" });
    for (let i = 0; i < 7; i++) { fireEvent.click(toy); vi.advanceTimersByTime(100); }
    expect(opened).toHaveBeenCalledTimes(1);
    expect(document.querySelector(".toy-spin")).toBeTruthy();
    window.removeEventListener(SECRET_EVENT, opened);
  });
});

describe("result stars", () => {
  it("gives 0 to 3 stars by score", () => {
    expect([0, 29, 30, 59, 60, 89, 90, 100].map(starsFor)).toEqual([0, 0, 1, 1, 2, 2, 3, 3]);
  });
});
