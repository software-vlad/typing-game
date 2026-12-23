import { create } from 'zustand';
import { ThemeMode, CorpusBook, RunSummary } from '../types/game';

interface ProfileState {
  themeMode: ThemeMode;
  selectedBook: CorpusBook;
  includePunctuation: boolean;
  strictCaps: boolean;
  totalXp: number;
  bestWpm: number;
  averageAccuracy: number;
  totalWordsTyped: number;
  hasSeenWelcome: boolean;
  showWelcome: boolean;
  history: RunSummary[];

  toggleTheme: () => void;
  setBook: (book: CorpusBook) => void;
  togglePunctuation: () => void;
  toggleStrictCaps: () => void;
  dismissWelcome: () => void;
  openWelcome: () => void;
  recordRun: (summary: RunSummary) => void;
}

export const useProfileStore = create<ProfileState>((set) => ({
  themeMode: 'dark',
  selectedBook: 'sherlock',
  includePunctuation: true,
  strictCaps: true,
  totalXp: 180,
  bestWpm: 0,
  averageAccuracy: 100,
  totalWordsTyped: 0,
  hasSeenWelcome: false,
  showWelcome: true, // Shows on first launch!
  history: [],

  toggleTheme: () =>
    set((state) => ({ themeMode: state.themeMode === 'dark' ? 'light' : 'dark' })),

  setBook: (book) => set({ selectedBook: book }),

  togglePunctuation: () =>
    set((state) => ({ includePunctuation: !state.includePunctuation })),

  toggleStrictCaps: () =>
    set((state) => ({ strictCaps: !state.strictCaps })),

  dismissWelcome: () =>
    set({ hasSeenWelcome: true, showWelcome: false }),

  openWelcome: () =>
    set({ showWelcome: true }),

  recordRun: (summary) =>
    set((state) => {
      const runs = [summary, ...state.history.slice(0, 24)];
      const totalWords = runs.reduce((acc, r) => acc + Math.round((r.wpm * (r.duration || 20)) / 60), 0);
      const avgAcc = Math.round(runs.reduce((acc, r) => acc + r.accuracy, 0) / runs.length);

      return {
        totalXp: state.totalXp + summary.xpEarned,
        bestWpm: Math.max(state.bestWpm, summary.wpm),
        averageAccuracy: avgAcc,
        totalWordsTyped: totalWords,
        history: runs,
      };
    }),
}));
