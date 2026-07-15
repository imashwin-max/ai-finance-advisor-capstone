import { describe, it, expect, vi, beforeEach } from "vitest";
import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { BudgetLimitsForm } from "./BudgetLimitsForm";
import type { BudgetLimit } from "../types/budget";

const sampleLimits: BudgetLimit[] = [
  { id: 1, category: "Food", monthly_limit: 400 },
  { id: 2, category: "Transport", monthly_limit: 150 },
];

describe("BudgetLimitsForm", () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it("loads limits and associates a visible label with each amount input", async () => {
    const loadLimits = vi.fn().mockResolvedValue(sampleLimits);
    render(<BudgetLimitsForm loadLimits={loadLimits} saveLimits={vi.fn()} />);

    expect(await screen.findByLabelText("Food")).toBeInTheDocument();
    expect(screen.getByLabelText("Transport")).toBeInTheDocument();
    expect(loadLimits).toHaveBeenCalledTimes(1);
  });

  it("shows a per-field alert when a limit is zero and does not call save", async () => {
    const user = userEvent.setup();
    const saveLimits = vi.fn();
    render(
      <BudgetLimitsForm
        loadLimits={vi.fn().mockResolvedValue(sampleLimits)}
        saveLimits={saveLimits}
      />,
    );

    const food = await screen.findByLabelText("Food");
    await user.clear(food);
    await user.type(food, "0");
    await user.click(screen.getByRole("button", { name: /save budget limits/i }));

    expect(await screen.findByText(/must be greater than \$0/i)).toHaveAttribute(
      "role",
      "alert",
    );
    expect(saveLimits).not.toHaveBeenCalled();
  });

  it("rejects amounts above $1,000,000", async () => {
    const user = userEvent.setup();
    const saveLimits = vi.fn();
    render(
      <BudgetLimitsForm
        loadLimits={vi.fn().mockResolvedValue(sampleLimits)}
        saveLimits={saveLimits}
      />,
    );

    const food = await screen.findByLabelText("Food");
    await user.clear(food);
    await user.type(food, "1000001");
    await user.click(screen.getByRole("button", { name: /save budget limits/i }));

    expect(await screen.findByText(/must be \$1,000,000 or less/i)).toBeInTheDocument();
    expect(saveLimits).not.toHaveBeenCalled();
  });

  it("calls saveLimits with parsed values and announces success politely", async () => {
    const user = userEvent.setup();
    const saveLimits = vi.fn().mockImplementation(async (limits: BudgetLimit[]) => limits);

    render(
      <BudgetLimitsForm
        loadLimits={vi.fn().mockResolvedValue(sampleLimits)}
        saveLimits={saveLimits}
      />,
    );

    const food = await screen.findByLabelText("Food");
    await user.clear(food);
    await user.type(food, "500");
    await user.click(screen.getByRole("button", { name: /save budget limits/i }));

    await waitFor(() => expect(saveLimits).toHaveBeenCalledTimes(1));
    expect(saveLimits).toHaveBeenCalledWith([
      expect.objectContaining({ category: "Food", monthly_limit: 500 }),
      expect.objectContaining({ category: "Transport", monthly_limit: 150 }),
    ]);

    const status = await screen.findByRole("status");
    expect(status).toHaveTextContent(/budget limits saved successfully/i);
  });

  it("surfaces load failures in an alert region", async () => {
    render(
      <BudgetLimitsForm
        loadLimits={vi.fn().mockRejectedValue(new Error("Network down"))}
        saveLimits={vi.fn()}
      />,
    );

    expect(await screen.findByRole("alert")).toHaveTextContent(/network down/i);
  });
});
