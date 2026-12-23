import { create } from 'zustand';
import { GameStatus, RunSummary, TurboTier, SampledPassage } from '../types/game';
import { sampleContiguousPassage, formatPassageTokens } from '../engine/corpus';
import { calculateWpm, calculateAccuracy, calculateRating, calculateConsistency, calculateThumbDistribution } from '../engine/typing';
import { triggerSubtleHaptic, triggerVictoryHaptic, triggerErrorHaptic } from '../engine/haptics';
import { playfulAudio } from '../engine/audio';
import { useProfileStore } from './profile-store';

interface GameState {
  currentPassage: SampledPassage | null;
  status: GameStatus;
  words: string[];
  wordIndex: number;
  inputBuffer: string;

  timeElapsed: number;
  correctChars: number;
  totalChars: number;
  mistakes: number;
  streak: number;
  maxStreak: number;

  turboTier: TurboTier;
  peakTurbo: TurboTier;
  activePowerupText: string | null;

  wpm: number;
  rawCpm: number;
  peakBurstWpm: number;
  accuracy: number;
  keystrokeTimestamps: number[];
  typedCharacters: string[];
  lastSummary: RunSummary | null;

  startNewChallenge: () => void;
  handleInput: (text: string) => void;
  tickTimer: () => void;
  finishGame: () => void;
  resetGame: () => void;
}

export const useGameStore = create<GameState>((set, get) => ({
  currentPassage: null,
  status: 'idle',
  words: [],
  wordIndex: 0,
  inputBuffer: '',
  timeElapsed: 0,
  correctChars: 0,
  totalChars: 0,
  mistakes: 0,
  streak: 0,
  maxStreak: 0,
  turboTier: 'none',
  peakTurbo: 'none',
  activePowerupText: null,
  wpm: 0,
  rawCpm: 0,
  peakBurstWpm: 0,
  accuracy: 100,
  keystrokeTimestamps: [],
  typedCharacters: [],
  lastSummary: null,

  startNewChallenge: () => {
    const { selectedBook, includePunctuation, strictCaps } = useProfileStore.getState();
    const passage = sampleContiguousPassage(selectedBook, 6);
    const formattedWords = formatPassageTokens(passage.rawText, includePunctuation, strictCaps);

    set({
      currentPassage: passage,
      status: 'running',
      words: formattedWords,
      wordIndex: 0,
      inputBuffer: '',
      timeElapsed: 0,
      correctChars: 0,
      totalChars: 0,
      mistakes: 0,
      streak: 0,
      maxStreak: 0,
      turboTier: 'none',
      peakTurbo: 'none',
      activePowerupText: null,
      wpm: 0,
      rawCpm: 0,
      peakBurstWpm: 0,
      accuracy: 100,
      keystrokeTimestamps: [],
      typedCharacters: [],
      lastSummary: null,
    });
  },

  handleInput: (text: string) => {
    const {
      status,
      words,
      wordIndex,
      inputBuffer,
      streak,
      maxStreak,
      correctChars,
      totalChars,
      mistakes,
      timeElapsed,
      peakBurstWpm,
      peakTurbo,
      keystrokeTimestamps,
      typedCharacters,
    } = get();

    if (status !== 'running' || wordIndex >= words.length) return;

    if (text === ' ' || (text.startsWith(' ') && inputBuffer.length === 0)) {
      set({ inputBuffer: '' });
      return;
    }

    const currentWord = words[wordIndex];
    const isLastWord = wordIndex === words.length - 1;
    const now = Date.now();
    const updatedTimestamps = [...keystrokeTimestamps, now];

    const threeSecsAgo = now - 3000;
    const recentKeys = updatedTimestamps.filter((t) => t >= threeSecsAgo).length;
    const currentBurst = calculateWpm(recentKeys, 3);
    const newPeakBurst = Math.max(peakBurstWpm, currentBurst);

    // 1. AUTO-FINISH ON LAST WORD
    if (isLastWord && (text === currentWord || (text.endsWith(' ') && text.trim() === currentWord))) {
      playfulAudio.playCelebrationFanfare();
      triggerVictoryHaptic();
      const newCorrect = correctChars + currentWord.length;
      const newTotal = totalChars + currentWord.length;
      const elapsed = Math.max(1, timeElapsed);

      set({
        inputBuffer: text,
        correctChars: newCorrect,
        totalChars: newTotal,
        wpm: calculateWpm(newCorrect, elapsed),
        accuracy: calculateAccuracy(newCorrect, newTotal),
      });

      get().finishGame();
      return;
    }

    // 2. SPACE PRESSED: Word advance
    if (text.endsWith(' ')) {
      const typed = text.trim();
      if (typed.length === 0) {
        set({ inputBuffer: '' });
        return;
      }

      const isExactMatch = typed === currentWord;

      if (isExactMatch) {
        playfulAudio.playWordSnap();
        triggerSubtleHaptic();
        const newStreak = streak + 1;
        const newCorrect = correctChars + currentWord.length + 1;
        const newTotal = totalChars + currentWord.length + 1;
        const elapsed = Math.max(1, timeElapsed);

        let newTurbo: TurboTier = 'none';
        let powerupBanner: string | null = null;

        if (newStreak >= 40) {
          newTurbo = 'star';
          powerupBanner = '⭐ 40X STAR POWER!';
        } else if (newStreak >= 25) {
          newTurbo = 'ultra';
          powerupBanner = '🍄 25X ULTRA-TURBO!';
        } else if (newStreak >= 15) {
          newTurbo = 'super';
          powerupBanner = '🔥 15X SUPER-TURBO!';
        } else if (newStreak >= 8) {
          newTurbo = 'mini';
          playfulAudio.playMiniTurbo();
          powerupBanner = '⚡ 8X MINI-TURBO!';
        }

        const tierRanks: Record<TurboTier, number> = { none: 0, mini: 1, super: 2, ultra: 3, star: 4 };
        const updatedPeak = tierRanks[newTurbo] > tierRanks[peakTurbo] ? newTurbo : peakTurbo;

        set({
          wordIndex: wordIndex + 1,
          inputBuffer: '',
          streak: newStreak,
          maxStreak: Math.max(maxStreak, newStreak),
          turboTier: newTurbo,
          peakTurbo: updatedPeak,
          activePowerupText: powerupBanner,
          correctChars: newCorrect,
          totalChars: newTotal,
          wpm: calculateWpm(newCorrect, elapsed),
          rawCpm: Math.round((newTotal / elapsed) * 60),
          peakBurstWpm: newPeakBurst,
          accuracy: calculateAccuracy(newCorrect, newTotal),
          keystrokeTimestamps: updatedTimestamps,
          typedCharacters: [...typedCharacters, ...typed.split('')],
        });

        if (powerupBanner) {
          setTimeout(() => {
            if (get().activePowerupText === powerupBanner) {
              set({ activePowerupText: null });
            }
          }, 1600);
        }
      } else {
        playfulAudio.playSoftError();
        triggerErrorHaptic();

        set({
          wordIndex: wordIndex + 1,
          inputBuffer: '',
          streak: 0,
          turboTier: 'none',
          mistakes: mistakes + 1,
          totalChars: totalChars + typed.length + 1,
          keystrokeTimestamps: updatedTimestamps,
        });
      }
      return;
    }

    // 3. REGULAR KEYSTROKE
    const isTypo = !currentWord.startsWith(text);

    if (isTypo) {
      playfulAudio.playSoftError();
      triggerErrorHaptic();
      set({
        inputBuffer: text,
        mistakes: mistakes + 1,
        totalChars: totalChars + 1,
        streak: 0,
        turboTier: 'none',
        keystrokeTimestamps: updatedTimestamps,
      });
    } else {
      playfulAudio.playKeypress(streak);
      triggerSubtleHaptic();
      const elapsed = Math.max(1, timeElapsed);
      const isProgressing = text.length > inputBuffer.length;
      const newCorrect = isProgressing ? correctChars + 1 : correctChars;
      const newTotal = isProgressing ? totalChars + 1 : totalChars;
      const lastChar = text[text.length - 1];

      set({
        inputBuffer: text,
        correctChars: newCorrect,
        totalChars: newTotal,
        wpm: calculateWpm(newCorrect, elapsed),
        rawCpm: Math.round((newTotal / elapsed) * 60),
        peakBurstWpm: newPeakBurst,
        accuracy: calculateAccuracy(newCorrect, newTotal),
        keystrokeTimestamps: updatedTimestamps,
        typedCharacters: lastChar ? [...typedCharacters, lastChar] : typedCharacters,
      });
    }
  },

  tickTimer: () => {
    const { timeElapsed, status, correctChars, totalChars } = get();
    if (status !== 'running') return;
    const nextElapsed = timeElapsed + 1;
    set({
      timeElapsed: nextElapsed,
      wpm: calculateWpm(correctChars, nextElapsed),
      rawCpm: Math.round((totalChars / nextElapsed) * 60),
    });
  },

  finishGame: () => {
    const { wpm, rawCpm, peakBurstWpm, accuracy, maxStreak, peakTurbo, mistakes, currentPassage, timeElapsed, keystrokeTimestamps, typedCharacters } = get();

    const intervals: number[] = [];
    for (let i = 1; i < keystrokeTimestamps.length; i++) {
      intervals.push(keystrokeTimestamps[i] - keystrokeTimestamps[i - 1]);
    }

    const consistency = calculateConsistency(intervals);
    const { left, right } = calculateThumbDistribution(typedCharacters);
    const rating = calculateRating(wpm, accuracy);
    const xpEarned = Math.max(25, Math.floor(wpm * (accuracy / 100) * 1.5));

    const summary: RunSummary = {
      wpm,
      rawCpm,
      peakBurstWpm,
      accuracy,
      consistency,
      maxStreak,
      peakTurbo,
      mistakes,
      rating,
      xpEarned,
      leftThumbRatio: left,
      rightThumbRatio: right,
      bookTitle: currentPassage?.sourceTitle || 'Public Corpus 6-Line Sprint',
      duration: timeElapsed,
      timestamp: Date.now(),
    };

    useProfileStore.getState().recordRun(summary);
    set({ status: 'finished', lastSummary: summary });
  },

  resetGame: () => {
    set({ status: 'idle', inputBuffer: '', wordIndex: 0, wpm: 0, streak: 0, turboTier: 'none', lastSummary: null });
  },
}));
