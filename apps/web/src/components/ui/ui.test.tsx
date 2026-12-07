// @vitest-environment jsdom
import { act, cleanup, fireEvent, render, screen } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import { Button } from "./Button";
import { Card } from "./Card";
import { EmptyState } from "./EmptyState";
import { Field } from "./Field";
import { PixelIcon, type PixelIconName } from "./PixelIcon";
import { Sheet } from "./Sheet";
import { ToastProvider, useToast } from "./Toast";

afterEach(cleanup);

describe("Button", () => {
  it("is a 44 px touch target and calls onClick", () => {
    const onClick = vi.fn();
    render(<Button onClick={onClick}>Go</Button>);
    const b = screen.getByRole("button", { name: "Go" });
    expect(b.className).toContain("min-h-11");
    expect(b.getAttribute("type")).toBe("button");
    fireEvent.click(b);
    expect(onClick).toHaveBeenCalledOnce();
  });
  it("is disabled and marked busy while busy", () => {
    render(<Button busy>Save</Button>);
    const b = screen.getByRole("button", { name: "Save" }) as HTMLButtonElement;
    expect(b.disabled).toBe(true);
    expect(b.getAttribute("aria-busy")).toBe("true");
  });
});

describe("Card", () => {
  it("renders its title as a heading", () => {
    render(<Card title="Profile"><p>x</p></Card>);
    expect(screen.getByRole("heading", { name: "Profile" })).toBeTruthy();
  });
});

describe("Field", () => {
  it("labels the input and links the hint and error", () => {
    render(<Field label="Email" hint="Use your own" error="Bad email" />);
    const input = screen.getByLabelText("Email");
    expect(input.getAttribute("aria-invalid")).toBe("true");
    const described = input.getAttribute("aria-describedby") ?? "";
    expect(described.split(" ")).toHaveLength(2);
    expect(screen.getByRole("alert").textContent).toBe("Bad email");
  });
});

describe("EmptyState", () => {
  it("shows a title, body and action", () => {
    render(<EmptyState title="Nothing yet" body="Come back later" action={<Button>Start</Button>} />);
    expect(screen.getByRole("heading", { name: "Nothing yet" })).toBeTruthy();
    expect(screen.getByText("Come back later")).toBeTruthy();
    expect(screen.getByRole("button", { name: "Start" })).toBeTruthy();
  });
});

describe("Sheet", () => {
  it("opens as a labelled dialog and closes", () => {
    const onClose = vi.fn();
    const { rerender } = render(<Sheet open title="Delete account" onClose={onClose}><p>Sure?</p></Sheet>);
    const dialog = screen.getByRole("dialog", { name: "Delete account" });
    expect(dialog.hasAttribute("open")).toBe(true);
    rerender(<Sheet open={false} title="Delete account" onClose={onClose}><p>Sure?</p></Sheet>);
    expect(dialog.hasAttribute("open")).toBe(false);
  });
});

describe("Toast", () => {
  function Trigger() {
    const show = useToast();
    return <Button onClick={() => show("Saved.", "success")}>Save</Button>;
  }
  it("announces a message and removes it after the timeout", () => {
    vi.useFakeTimers();
    render(<ToastProvider timeoutMs={1000}><Trigger /></ToastProvider>);
    fireEvent.click(screen.getByRole("button", { name: "Save" }));
    expect(screen.getByRole("status").textContent).toBe("Saved.");
    act(() => { vi.advanceTimersByTime(1001); });
    expect(screen.queryByRole("status")).toBeNull();
    vi.useRealTimers();
  });
});

describe("PixelIcon", () => {
  const names: PixelIconName[] = ["home", "pencil", "chart", "calendar", "person", "timer", "notebook", "folder", "books", "trophy", "gamepad", "board"];
  it.each(names)("%s is drawn inside its 12×12 grid and hidden from screen readers", (name) => {
    const { container } = render(<PixelIcon name={name} />);
    const svg = container.querySelector("svg")!;
    expect(svg.getAttribute("aria-hidden")).toBe("true");
    const rects = [...svg.querySelectorAll("rect")];
    expect(rects.length).toBeGreaterThan(20);
    for (const r of rects) {
      expect(Number(r.getAttribute("x"))).toBeLessThan(12);
      expect(Number(r.getAttribute("y"))).toBeLessThan(12);
    }
  });
});
