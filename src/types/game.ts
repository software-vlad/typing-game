export type CorpusBook =
  | 'sherlock'
  | 'alice'
  | 'aurelius'
  | 'frankenstein'
  | 'pride_prejudice'
  | 'dracula'
  | 'verne';

export type GameStatus = 'idle' | 'running' | 'finished';
export type TurboTier = 'none' | 'mini' | 'super' | 'ultra' | 'star';
export type FlowRating = 'Star Master' | 'Triple Crown' | 'Diamond' | 'Gold' | 'Standard';
export type ThemeMode = 'dark' | 'light';

export interface SampledPassage {
  id: string;
  sourceTitle: string;
  author: string;
  rawText: string;
  lineCount: number;
}

export interface RunSummary {
  wpm: number;
  rawCpm: number;
  peakBurstWpm: number;
  accuracy: number;
  consistency: number;
  maxStreak: number;
  peakTurbo: TurboTier;
  mistakes: number;
  rating: FlowRating;
  xpEarned: number;
  leftThumbRatio: number;
  rightThumbRatio: number;
  bookTitle: string;
  duration: number;
  timestamp: number;
}
