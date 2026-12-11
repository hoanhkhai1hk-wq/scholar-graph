"use client";
import { createContext } from "react";
export const ResearchGroupContext = createContext<string | undefined>(undefined);
export interface ResearchGroup { id: string; name: string; description: string; paper_ids: string[]; version: number; updated_at: string; }
