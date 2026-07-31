import { getToken } from "./client";

const API_BASE = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

export type CategoryTotal = {
  category: string;
  total: number;
};

export type ComparisonFlag = {
  category: string;
  current_total: number;
  previous_total: number;
  increase: number;
  percentage_increase: number;
};

export type WeeklyReviewResponse = {
  summary: {
    period: {
      start_date: string;
      end_date: string;
    };
    transaction_count: number;
    duplicate_rows_excluded: number;
    total_expense_spending: number;
    category_totals: CategoryTotal[];
    comparison_available: boolean;
    previous_period: {
      start_date: string;
      end_date: string;
      total_expense_spending: number;
    } | null;
    higher_than_previous_week_flags: ComparisonFlag[];
  };
  review: string;
  data_note: string;
};

export async function uploadWeeklyReview(file: File): Promise<WeeklyReviewResponse> {
  const token = getToken();
  if (!token) {
    throw new Error("You are not signed in.");
  }

  const formData = new FormData();
  formData.append("file", file);

  const response = await fetch(`${API_BASE}/review/weekly`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${token}`,
    },
    body: formData,
  });

  if (!response.ok) {
    try {
      const payload = await response.json();
      throw new Error(payload.detail ?? "Unable to create a weekly review.");
    } catch (error) {
      if (error instanceof Error && error.message !== "Unexpected end of JSON input") {
        throw error;
      }
      throw new Error("Unable to create a weekly review.");
    }
  }

  return response.json() as Promise<WeeklyReviewResponse>;
}
