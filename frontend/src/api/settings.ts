import { apiClient } from "./client";
import type { BudgetLimit } from "../types/budget";

export async function getBudgetLimits(): Promise<BudgetLimit[]> {
  return apiClient.get<BudgetLimit[]>("/settings/budget-limits");
}

export async function updateBudgetLimits(limits: BudgetLimit[]): Promise<BudgetLimit[]> {
  return apiClient.put<BudgetLimit[]>("/settings/budget-limits", { limits });
}
