import { FlowRating } from '../types/game';

const LEFT_KEYS = new Set(['q','w','e','r','t','a','s','d','f','g','z','x','c','v','b','1','2','3','4','5']);

export const calculateWpm = (correctChars: number, elapsedSec: number): number => {
  if (elapsedSec <= 0) return 0;
  const minutes = elapsedSec / 60;
  const words = correctChars / 5;
  return Math.max(0, Math.round(words / minutes));
};

export const calculateAccuracy = (correctChars: number, totalChars: number): number => {
  if (totalChars === 0) return 100;
  return Math.min(100, Math.max(0, Math.round((correctChars / totalChars) * 100)));
};

export const calculateRating = (wpm: number, accuracy: number): FlowRating => {
  if (wpm >= 75 && accuracy >= 97) return 'Star Master';
  if (wpm >= 60 && accuracy >= 94) return 'Triple Crown';
  if (wpm >= 45 && accuracy >= 90) return 'Diamond';
  if (wpm >= 30 && accuracy >= 85) return 'Gold';
  return 'Standard';
};

export const calculateConsistency = (intervals: number[]): number => {
  if (intervals.length < 5) return 94;
  const mean = intervals.reduce((a, b) => a + b, 0) / intervals.length;
  const variance = intervals.reduce((sum, val) => sum + Math.pow(val - mean, 2), 0) / intervals.length;
  const stdDev = Math.sqrt(variance);
  return Math.max(45, Math.min(99, Math.round(100 - stdDev * 0.14)));
};

export const calculateThumbDistribution = (chars: string[]): { left: number; right: number } => {
  if (chars.length === 0) return { left: 50, right: 50 };
  let leftCount = 0;
  for (const c of chars) {
    if (LEFT_KEYS.has(c.toLowerCase())) leftCount++;
  }
  const left = Math.round((leftCount / chars.length) * 100);
  return { left, right: 100 - left };
};
