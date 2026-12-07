// @vitest-environment jsdom
import { act, cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { I18nProvider } from "@/i18n/provider";
import { optionOrder, toDisplay } from "@/lib/quiz/shuffle";
import type { SessionState } from "@/lib/quiz/types";
import { QuizRunner } from "./QuizRunner";

const rpc = vi.fn();
vi.mock("@/lib/supabase/client", () => ({ getBrowserSupabase: () => ({ rpc }) }));
// eslint-disable-next-line @next/next/no-img-element -- stand-in for next/image in jsdom
vi.mock("next/image", () => ({ default: (p: { alt: string; src: string }) => <img alt={p.alt} src={p.src} /> }));
vi.mock("@/app/(app)/practise/actions", () => ({ startQuiz: vi.fn() }));

const SESSION = "11111111-2222-3333-4444-555555555555";
function state(answered = 0): SessionState {
  return {
    session_id: SESSION, mode: "quick", chapter_id: "SL_OL.SCI.G10.C01", ends_at: null, server_now: null, past_paper_id: null, submitted: false,
    questions: [0, 1, 2].map((i) => ({
      id: `Q${i}`, kind: "mcq", stem: `Question ${i}?`, options: [`right ${i}`, `wrong a${i}`, `wrong b${i}`, `wrong c${i}`],
      image_url: null, image_caption: null, position: i + 1, fallback: false, pastYear: null,
      answer: i < answered ? { is_correct: true, correct_index: 0, correct_text: null, explanation: "ok", time_ms: 3000, chosen_index: 0 } : null,
    })),
  };
}
const renderQuiz = (s: SessionState) => render(<I18nProvider locale="en"><QuizRunner initial={s} /></I18nProvider>);
const optionButton = (q: number, original: number) =>
  screen.getAllByRole("button", { pressed: false }).find((b) => b.textContent?.includes(state().questions[q].options![original]))!;

beforeEach(() => {
  rpc.mockReset();
  vi.spyOn(window, "confirm").mockReturnValue(true);
});
afterEach(cleanup);

describe("QuizRunner", () => {
  it("sends the ORIGINAL option index and shows feedback, time and explanation", async () => {
    rpc.mockResolvedValueOnce({ data: { is_correct: false, correct_index: 0, correct_text: null, explanation: "Because 0.", time_ms: 4200 }, error: null });
    renderQuiz(state());
    fireEvent.click(optionButton(0, 2));
    await screen.findByText("✗ Not quite");
    expect(rpc).toHaveBeenCalledWith("mark_answer", { p_session_id: SESSION, p_question_id: "Q0", p_chosen_index: 2 });
    expect(screen.getByText("Correct answer: right 0")).toBeTruthy();
    expect(screen.getByText("Answered in 4.2 s")).toBeTruthy();
    expect(screen.getByText(/Because 0\./)).toBeTruthy();
    // options are locked once answered
    for (const b of screen.getAllByRole("group")[0].querySelectorAll("button")) expect((b as HTMLButtonElement).disabled).toBe(true);
  });

  it("marks the chosen option with aria-pressed and uses icons, not only colour", async () => {
    rpc.mockResolvedValueOnce({ data: { is_correct: true, correct_index: 0, correct_text: null, explanation: null, time_ms: 2000 }, error: null });
    renderQuiz(state());
    fireEvent.click(optionButton(0, 0));
    await screen.findByText(/✓ Correct/);
    const chosen = screen.getAllByRole("button").find((b) => b.getAttribute("aria-pressed") === "true");
    expect(chosen?.textContent).toContain("✓");
  });

  it("queues an answer while offline and completes it when back online", async () => {
    rpc.mockResolvedValueOnce({ data: null, error: { message: "TypeError: Failed to fetch" } })
       .mockResolvedValueOnce({ data: { is_correct: true, correct_index: 0, correct_text: null, explanation: null, time_ms: 9000 }, error: null });
    renderQuiz(state());
    fireEvent.click(optionButton(0, 0));
    await screen.findByText(/Saving… your answer will be sent/);
    await act(async () => { window.dispatchEvent(new Event("online")); });
    await screen.findByText(/✓ Correct/);
    expect(rpc).toHaveBeenCalledTimes(2);
  });

  it("is hosted by the chapter's Science guide, who reacts to each answer", async () => {
    rpc.mockResolvedValueOnce({ data: { is_correct: false, correct_index: 0, correct_text: null, explanation: null, time_ms: 2000 }, error: null });
    renderQuiz(state()); // SCI.G10.C01 is Biology
    const guide = screen.getByTestId("mascot");
    expect(guide.dataset.mascot).toBe("bino");
    expect(screen.getByTestId("companion").dataset.companion).toBe("moss");
    expect(guide.textContent).toContain("Hi, I'm Bino!");
    fireEvent.click(optionButton(0, 1));
    await screen.findByText("✗ Not quite");
    await waitFor(() => expect(guide.dataset.anim).toBe("wrong"));
  });

  it("has no guide in an ICT quiz", () => {
    render(<I18nProvider locale="en"><QuizRunner initial={{ ...state(), chapter_id: "SL_OL.ICT.G10.C01" }} /></I18nProvider>);
    expect(screen.queryByTestId("mascot")).toBeNull();
  });

  it("resumes at the first unanswered question", () => {
    renderQuiz(state(2));
    expect(screen.getByRole("heading", { name: /Question 2\?/ })).toBeTruthy();
    expect(screen.getByText("Question 3 of 3")).toBeTruthy();
  });

  it("supports keys 1-4 and Enter", async () => {
    rpc.mockResolvedValueOnce({ data: { is_correct: true, correct_index: 0, correct_text: null, explanation: null, time_ms: 2500 }, error: null });
    renderQuiz(state());
    const pos = toDisplay(optionOrder(`${SESSION}:Q0`, 4), 0);
    fireEvent.keyDown(window, { key: String(pos + 1) });
    await screen.findByText(/✓ Correct/);
    expect(rpc.mock.calls[0][1].p_chosen_index).toBe(0);
    fireEvent.keyDown(window, { key: "Enter" });
    expect(await screen.findByRole("heading", { name: /Question 1\?/ })).toBeTruthy();
  });

  it("submits after the last question and shows the result card", async () => {
    rpc.mockResolvedValueOnce({ data: { is_correct: false, correct_index: 0, correct_text: null, explanation: null, time_ms: 5000 }, error: null })
       .mockResolvedValueOnce({ data: { score: 2, total: 3, percent: 66.7, grade_letter: "B", median_time_ms: 4000, flagged: false,
         per_question: [{ question_id: "Q2", is_correct: false, answered: true, correct_index: 0, correct_text: null, explanation: "see", time_ms: 5000 }] }, error: null });
    renderQuiz(state(2));
    fireEvent.click(optionButton(2, 1));
    fireEvent.click(await screen.findByRole("button", { name: "See my result" }));
    await screen.findByRole("heading", { name: "Your result" });
    expect(rpc).toHaveBeenLastCalledWith("submit_session", { p_session_id: SESSION });
    expect(screen.getByText(/67% · Grade B/)).toBeTruthy();
    expect(screen.getByText("Correct answer: right 2")).toBeTruthy();
    await waitFor(() => expect(screen.getByRole("button", { name: "Retry wrong ones" })).toBeTruthy());
  });
});
