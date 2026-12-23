#!/usr/bin/env python3
"""
Thumby UI/UX & Game Engine Overhaul Script
Overwrites project files with cleaned, polished, and fully-styled code.
"""

import os

FILES = {}

# =====================================================================
# 1. src/types/game.ts
# =====================================================================
FILES["src/types/game.ts"] = '''export type CorpusBook =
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
'''

# =====================================================================
# 2. src/styles/theme.ts
# =====================================================================
FILES["src/styles/theme.ts"] = '''export interface AppTheme {
  isDark: boolean;
  colors: {
    background: string;
    surface: string;
    surfaceElevated: string;
    border: string;
    borderHighlight: string;
    textPrimary: string;
    textSecondary: string;
    textMuted: string;

    primaryBtn: string;
    primaryBtnShadow: string;
    secondaryBtn: string;
    secondaryBtnShadow: string;
    actionYellow: string;
    actionYellowShadow: string;
    actionBlue: string;
    actionBlueShadow: string;

    correct: string;
    error: string;
    errorBackground: string;
    cursor: string;

    turboMini: string;
    turboSuper: string;
    turboUltra: string;
    turboStar: string;
    feverFire: string;
    feverGold: string;
    accent: string;

    teleprompterBg: string;
    teleprompterActiveRow: string;
    gaugeTrack: string;
    modalOverlay: string;
  };
  spacing: {
    xs: number;
    sm: number;
    md: number;
    lg: number;
    xl: number;
  };
  radius: {
    xs: number;
    sm: number;
    md: number;
    lg: number;
    pill: number;
  };
}

export const darkTheme: AppTheme = {
  isDark: true,
  colors: {
    background: '#0F131F',
    surface: '#182032',
    surfaceElevated: '#222D46',
    border: '#2B3856',
    borderHighlight: '#4B6194',
    textPrimary: '#FFFFFF',
    textSecondary: '#94A3B8',
    textMuted: '#506184',

    primaryBtn: '#22C55E',
    primaryBtnShadow: '#15803D',
    secondaryBtn: '#222D46',
    secondaryBtnShadow: '#141B2D',
    actionYellow: '#FACC15',
    actionYellowShadow: '#CA8A04',
    actionBlue: '#38BDF8',
    actionBlueShadow: '#0284C7',

    correct: '#22C55E',
    error: '#EF4444',
    errorBackground: 'rgba(239, 68, 68, 0.25)',
    cursor: '#FACC15',

    turboMini: '#38BDF8',
    turboSuper: '#FB923C',
    turboUltra: '#C084FC',
    turboStar: '#FDE047',
    feverFire: '#FF453A',
    feverGold: '#FFD60A',
    accent: '#818CF8',

    teleprompterBg: '#131A2B',
    teleprompterActiveRow: '#1E293F',
    gaugeTrack: '#222D46',
    modalOverlay: 'rgba(7, 10, 18, 0.88)',
  },
  spacing: { xs: 6, sm: 10, md: 16, lg: 24, xl: 32 },
  radius: { xs: 8, sm: 12, md: 18, lg: 24, pill: 9999 },
};

export const lightTheme: AppTheme = {
  isDark: false,
  colors: {
    background: '#F6F4EB',
    surface: '#FFFFFF',
    surfaceElevated: '#EDE9DC',
    border: '#E2DCD0',
    borderHighlight: '#C7BDAB',
    textPrimary: '#1A1E29',
    textSecondary: '#64748B',
    textMuted: '#94A3B8',

    primaryBtn: '#16A34A',
    primaryBtnShadow: '#15803D',
    secondaryBtn: '#FFFFFF',
    secondaryBtnShadow: '#DAD3C4',
    actionYellow: '#EAB308',
    actionYellowShadow: '#CA8A04',
    actionBlue: '#0284C7',
    actionBlueShadow: '#0369A1',

    correct: '#16A34A',
    error: '#DC2626',
    errorBackground: 'rgba(220, 38, 38, 0.12)',
    cursor: '#D97706',

    turboMini: '#0284C7',
    turboSuper: '#EA580C',
    turboUltra: '#9333EA',
    turboStar: '#CA8A04',
    feverFire: '#E11D48',
    feverGold: '#D97706',
    accent: '#6366F1',

    teleprompterBg: '#FFFFFF',
    teleprompterActiveRow: '#F4F0E6',
    gaugeTrack: '#E6E0D4',
    modalOverlay: 'rgba(26, 30, 41, 0.65)',
  },
  spacing: { xs: 6, sm: 10, md: 16, lg: 24, xl: 32 },
  radius: { xs: 8, sm: 12, md: 18, lg: 24, pill: 9999 },
};
'''

# =====================================================================
# 3. src/styles/styles.ts
# =====================================================================
FILES["src/styles/styles.ts"] = '''import { StyleSheet, Platform } from 'react-native';
import { AppTheme } from './theme';

export const createAppStyles = (theme: AppTheme) => {
  const isWebOrTablet = Platform.OS === 'web';

  return StyleSheet.create({
    screenWrapper: {
      flex: 1,
      backgroundColor: theme.colors.background,
      alignItems: 'center',
    },
    screenContainer: {
      flex: 1,
      width: '100%',
      maxWidth: 900,
      paddingHorizontal: theme.spacing.md,
      paddingTop: Platform.OS === 'ios' ? 44 : 16,
      paddingBottom: 24,
      justifyContent: 'space-between',
    },
    rowBetween: {
      flexDirection: 'row',
      justifyContent: 'space-between',
      alignItems: 'center',
    },
    headerTitle: {
      fontSize: 26,
      fontWeight: '900',
      color: theme.colors.textPrimary,
      letterSpacing: -0.6,
    },
    headerSubtitle: {
      fontSize: 13,
      fontWeight: '700',
      color: theme.colors.textSecondary,
      marginTop: 2,
    },

    // Teleprompter Arena
    teleprompterContainer: {
      backgroundColor: theme.colors.teleprompterBg,
      borderColor: theme.colors.border,
      borderWidth: 2.5,
      borderBottomWidth: 6,
      borderRadius: theme.radius.lg,
      paddingVertical: theme.spacing.lg,
      paddingHorizontal: theme.spacing.md,
      minHeight: 240,
      justifyContent: 'center',
      alignItems: 'center',
      marginVertical: theme.spacing.xs,
      position: 'relative',
      overflow: 'hidden',
    },
    activeDeckRow: {
      flexDirection: 'row',
      flexWrap: 'wrap',
      justifyContent: 'center',
      alignItems: 'center',
      gap: 10,
      minHeight: 65,
    },
    previewDeckRow: {
      flexDirection: 'row',
      flexWrap: 'wrap',
      justifyContent: 'center',
      alignItems: 'center',
      gap: 10,
      marginTop: 14,
      paddingTop: 12,
      borderTopWidth: 2,
      borderTopColor: theme.colors.border,
      opacity: 0.45,
    },
    wordBox: {
      flexDirection: 'row',
      alignItems: 'center',
      paddingVertical: 5,
      paddingHorizontal: 10,
      borderRadius: theme.radius.xs,
    },
    wordBoxCurrent: {
      backgroundColor: theme.colors.teleprompterActiveRow,
      borderBottomWidth: 3.5,
      borderBottomColor: theme.colors.actionYellow,
      borderRadius: theme.radius.sm,
    },
    wordBoxError: {
      backgroundColor: theme.colors.errorBackground,
      borderRadius: theme.radius.xs,
    },
    paragraphFlow: {
      flexDirection: 'row',
      flexWrap: 'wrap',
      gap: 8,
      alignItems: 'center',
      justifyContent: 'center',
      padding: 10,
    },
    charFont: {
      fontSize: isWebOrTablet ? 34 : 26,
      fontFamily: Platform.OS === 'ios' ? 'Menlo' : 'monospace',
      fontWeight: '800',
      letterSpacing: 0.8,
    },
    charMuted: {
      color: theme.colors.textMuted,
    },
    charCorrect: {
      color: theme.colors.correct,
      fontWeight: '900',
    },
    charError: {
      color: theme.colors.error,
      backgroundColor: theme.colors.errorBackground,
      borderRadius: 4,
      textDecorationLine: 'underline',
    },
    caret: {
      width: 4,
      height: isWebOrTablet ? 32 : 26,
      backgroundColor: theme.colors.cursor,
      borderRadius: 2,
      marginHorizontal: 1,
    },

    // Tactile 3D Buttons
    button3DPrimary: {
      minHeight: 52,
      borderRadius: theme.radius.md,
      backgroundColor: theme.colors.primaryBtn,
      borderBottomWidth: 5,
      borderBottomColor: theme.colors.primaryBtnShadow,
      justifyContent: 'center',
      alignItems: 'center',
      paddingHorizontal: theme.spacing.lg,
    },
    button3DSecondary: {
      minHeight: 48,
      borderRadius: theme.radius.md,
      backgroundColor: theme.colors.secondaryBtn,
      borderWidth: 2,
      borderColor: theme.colors.border,
      borderBottomWidth: 5,
      borderBottomColor: theme.colors.secondaryBtnShadow,
      justifyContent: 'center',
      alignItems: 'center',
      paddingHorizontal: theme.spacing.md,
      paddingVertical: 8,
    },
    button3DText: {
      fontSize: 15,
      fontWeight: '900',
      letterSpacing: 0.5,
      textTransform: 'uppercase',
    },

    // Chunky HUD Cards
    statGrid: {
      flexDirection: 'row',
      gap: 8,
      marginVertical: theme.spacing.xs,
    },
    statCard: {
      backgroundColor: theme.colors.surface,
      borderColor: theme.colors.border,
      borderWidth: 2,
      borderBottomWidth: 4,
      borderRadius: theme.radius.md,
      paddingVertical: 10,
      paddingHorizontal: 6,
      alignItems: 'center',
      flex: 1,
    },
    statValue: {
      fontSize: 20,
      fontWeight: '900',
      color: theme.colors.textPrimary,
      fontFamily: Platform.OS === 'ios' ? 'Menlo' : 'monospace',
    },
    statLabel: {
      fontSize: 10,
      fontWeight: '900',
      color: theme.colors.textSecondary,
      textTransform: 'uppercase',
      letterSpacing: 0.8,
      marginTop: 2,
    },

    // Badges & Filter Pills
    toggleControlBar: {
      flexDirection: 'row',
      justifyContent: 'center',
      gap: 8,
      marginVertical: theme.spacing.xs,
    },
    toggleBadge: {
      paddingHorizontal: 12,
      paddingVertical: 7,
      borderRadius: theme.radius.pill,
      borderColor: theme.colors.border,
      borderWidth: 2,
      borderBottomWidth: 3.5,
      backgroundColor: theme.colors.surface,
    },
    toggleBadgeActive: {
      borderColor: theme.colors.actionYellow,
      borderBottomColor: theme.colors.actionYellowShadow,
      backgroundColor: theme.isDark ? '#262013' : '#FFF9E6',
    },
    toggleBadgeText: {
      fontSize: 12,
      fontWeight: '800',
      color: theme.colors.textSecondary,
    },
    toggleBadgeTextActive: {
      color: theme.colors.actionYellow,
      fontWeight: '900',
    },

    // Multiplier & Fever Badges
    multiplierBadge: {
      paddingHorizontal: 10,
      paddingVertical: 4,
      borderRadius: theme.radius.pill,
      borderWidth: 2,
      borderBottomWidth: 3,
    },
    multiplierText: {
      fontSize: 11,
      fontWeight: '900',
      letterSpacing: 0.5,
    },
    feverBarTrack: {
      height: 12,
      backgroundColor: theme.colors.gaugeTrack,
      borderRadius: theme.radius.pill,
      overflow: 'hidden',
    },
    feverBarFill: {
      height: '100%',
      borderRadius: theme.radius.pill,
    },

    // Thumb Gauge Bar
    thumbBarTrack: {
      height: 12,
      backgroundColor: theme.colors.gaugeTrack,
      borderRadius: theme.radius.pill,
      overflow: 'hidden',
      flexDirection: 'row',
      marginTop: 4,
    },
    thumbBarLeft: {
      height: '100%',
      backgroundColor: theme.colors.actionBlue,
    },
    thumbBarRight: {
      height: '100%',
      backgroundColor: theme.colors.actionYellow,
    },

    // Turbo Meter
    turboMeterContainer: {
      width: '100%',
      backgroundColor: theme.colors.surface,
      borderColor: theme.colors.border,
      borderWidth: 2,
      borderBottomWidth: 4,
      borderRadius: theme.radius.md,
      padding: 10,
      marginVertical: theme.spacing.xs,
      gap: 6,
    },
    turboTrack: {
      height: 12,
      backgroundColor: theme.colors.gaugeTrack,
      borderRadius: theme.radius.pill,
      overflow: 'hidden',
    },
    turboFill: {
      height: '100%',
      borderRadius: theme.radius.pill,
    },

    // Modal Overlays
    modalBackdrop: {
      position: 'absolute',
      top: 0,
      bottom: 0,
      left: 0,
      right: 0,
      backgroundColor: theme.colors.modalOverlay,
      justifyContent: 'center',
      alignItems: 'center',
      zIndex: 1000,
      padding: theme.spacing.md,
    },
    modalCard: {
      width: '100%',
      maxWidth: 480,
      backgroundColor: theme.colors.surface,
      borderColor: theme.colors.border,
      borderWidth: 2.5,
      borderBottomWidth: 6,
      borderRadius: theme.radius.lg,
      padding: theme.spacing.lg,
      alignItems: 'center',
      shadowColor: '#000',
      shadowOffset: { width: 0, height: 10 },
      shadowOpacity: 0.35,
      shadowRadius: 18,
      elevation: 12,
    },

    // Floating Powerup Toast
    powerupToast: {
      position: 'absolute',
      top: 60,
      alignSelf: 'center',
      paddingHorizontal: 20,
      paddingVertical: 9,
      borderRadius: theme.radius.pill,
      borderWidth: 2,
      borderBottomWidth: 4,
      zIndex: 100,
      alignItems: 'center',
      shadowColor: '#000',
      shadowOffset: { width: 0, height: 6 },
      shadowOpacity: 0.35,
      shadowRadius: 10,
      elevation: 8,
    },
    powerupToastText: {
      color: '#FFFFFF',
      fontSize: 14,
      fontWeight: '900',
      letterSpacing: 0.8,
      textTransform: 'uppercase',
    },

    // Cards
    compactCard: {
      backgroundColor: theme.colors.surface,
      borderColor: theme.colors.border,
      borderWidth: 2,
      borderBottomWidth: 4,
      borderRadius: theme.radius.md,
      padding: 12,
      marginVertical: 4,
    },

    focusOverlay: {
      position: 'absolute',
      top: 0,
      bottom: 0,
      left: 0,
      right: 0,
      backgroundColor: theme.isDark ? 'rgba(15, 19, 31, 0.92)' : 'rgba(246, 244, 235, 0.92)',
      justifyContent: 'center',
      alignItems: 'center',
      borderRadius: theme.radius.lg,
      zIndex: 10,
    },
    focusText: {
      fontSize: 14,
      fontWeight: '900',
      color: theme.colors.actionYellow,
      letterSpacing: 1.5,
      textTransform: 'uppercase',
    },
  });
};
'''

# =====================================================================
# 4. src/engine/audio.ts
# =====================================================================
FILES["src/engine/audio.ts"] = '''class PlayfulAudioEngine {
  private ctx: any = null;
  private isMuted: boolean = false;

  private getContext() {
    if (typeof window !== 'undefined') {
      const AudioCtx = window.AudioContext || (window as any).webkitAudioContext;
      if (AudioCtx) {
        if (!this.ctx) {
          this.ctx = new AudioCtx();
        }
        if (this.ctx.state === 'suspended') {
          this.ctx.resume();
        }
        return this.ctx;
      }
    }
    return null;
  }

  setMuted(muted: boolean) {
    this.isMuted = muted;
  }

  playKeypress(streak: number = 0) {
    if (this.isMuted) return;
    try {
      const ctx = this.getContext();
      if (!ctx) return;

      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      const filter = ctx.createBiquadFilter();

      filter.type = 'lowpass';
      filter.frequency.setValueAtTime(800 + Math.random() * 200, ctx.currentTime);

      const baseFreq = 320 + (streak % 10) * 16;
      osc.type = 'sine';
      osc.frequency.setValueAtTime(baseFreq, ctx.currentTime);
      osc.frequency.exponentialRampToValueAtTime(70, ctx.currentTime + 0.022);

      gain.gain.setValueAtTime(0.08, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + 0.022);

      osc.connect(filter);
      filter.connect(gain);
      gain.connect(ctx.destination);

      osc.start();
      osc.stop(ctx.currentTime + 0.025);
    } catch {}
  }

  playCelebrationFanfare() {
    if (this.isMuted) return;
    try {
      const ctx = this.getContext();
      if (!ctx) return;

      const notes = [
        { f: 523.25, d: 0.10, t: 0.00 },
        { f: 659.25, d: 0.10, t: 0.09 },
        { f: 783.99, d: 0.12, t: 0.18 },
        { f: 1046.50, d: 0.35, t: 0.28 },
      ];

      notes.forEach((n) => {
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = 'triangle';
        osc.frequency.setValueAtTime(n.f, ctx.currentTime + n.t);

        gain.gain.setValueAtTime(0.18, ctx.currentTime + n.t);
        gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + n.t + n.d);

        osc.connect(gain);
        gain.connect(ctx.destination);

        osc.start(ctx.currentTime + n.t);
        osc.stop(ctx.currentTime + n.t + n.d + 0.02);
      });
    } catch {}
  }

  playMiniTurbo() {
    if (this.isMuted) return;
    try {
      const ctx = this.getContext();
      if (!ctx) return;

      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = 'sine';
      osc.frequency.setValueAtTime(987.77, ctx.currentTime);
      osc.frequency.setValueAtTime(1318.51, ctx.currentTime + 0.06);

      gain.gain.setValueAtTime(0.15, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.28);

      osc.connect(gain);
      gain.connect(ctx.destination);

      osc.start();
      osc.stop(ctx.currentTime + 0.30);
    } catch {}
  }

  playWordSnap() {
    if (this.isMuted) return;
    try {
      const ctx = this.getContext();
      if (!ctx) return;

      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = 'triangle';
      osc.frequency.setValueAtTime(560, ctx.currentTime);
      osc.frequency.exponentialRampToValueAtTime(280, ctx.currentTime + 0.038);
      gain.gain.setValueAtTime(0.07, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.038);

      osc.connect(gain);
      gain.connect(ctx.destination);

      osc.start();
      osc.stop(ctx.currentTime + 0.042);
    } catch {}
  }

  playSoftError() {
    if (this.isMuted) return;
    try {
      const ctx = this.getContext();
      if (!ctx) return;

      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = 'sine';
      osc.frequency.setValueAtTime(140, ctx.currentTime);
      osc.frequency.exponentialRampToValueAtTime(50, ctx.currentTime + 0.08);
      gain.gain.setValueAtTime(0.10, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.08);

      osc.connect(gain);
      gain.connect(ctx.destination);

      osc.start();
      osc.stop(ctx.currentTime + 0.09);
    } catch {}
  }
}

export const playfulAudio = new PlayfulAudioEngine();
'''

# =====================================================================
# 5. src/components/button.tsx
# =====================================================================
FILES["src/components/button.tsx"] = '''import React from 'react';
import { Pressable, Text, ViewStyle } from 'react-native';
import Animated, { useSharedValue, useAnimatedStyle, withSpring } from 'react-native-reanimated';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';
import { triggerSubtleHaptic } from '../engine/haptics';

interface ButtonProps {
  label: string;
  onPress: () => void;
  theme: AppTheme;
  variant?: 'primary' | 'secondary' | 'yellow' | 'blue';
  subtitle?: string;
  style?: ViewStyle;
}

const AnimatedPressable = Animated.createAnimatedComponent(Pressable);

export const Button: React.FC<ButtonProps> = ({
  label,
  onPress,
  theme,
  variant = 'primary',
  subtitle,
  style,
}) => {
  const styles = createAppStyles(theme);
  const translateY = useSharedValue(0);

  const animatedStyle = useAnimatedStyle(() => ({
    transform: [{ translateY: translateY.value }],
  }));

  const handlePressIn = () => {
    translateY.value = withSpring(4, { damping: 15, stiffness: 300 });
  };

  const handlePressOut = () => {
    translateY.value = withSpring(0, { damping: 15, stiffness: 300 });
  };

  const handlePress = () => {
    triggerSubtleHaptic();
    onPress();
  };

  let btnStyle = styles.button3DPrimary;
  let textColor = '#FFFFFF';

  if (variant === 'secondary') {
    btnStyle = styles.button3DSecondary;
    textColor = theme.colors.textPrimary;
  } else if (variant === 'yellow') {
    btnStyle = [
      styles.button3DPrimary,
      { backgroundColor: theme.colors.actionYellow, borderBottomColor: theme.colors.actionYellowShadow },
    ] as any;
    textColor = '#1A1E29';
  } else if (variant === 'blue') {
    btnStyle = [
      styles.button3DPrimary,
      { backgroundColor: theme.colors.actionBlue, borderBottomColor: theme.colors.actionBlueShadow },
    ] as any;
    textColor = '#FFFFFF';
  }

  return (
    <AnimatedPressable
      style={[btnStyle, animatedStyle, style]}
      onPressIn={handlePressIn}
      onPressOut={handlePressOut}
      onPress={handlePress}
    >
      <Text style={[styles.button3DText, { color: textColor }]}>{label}</Text>
      {subtitle && (
        <Text style={[styles.headerSubtitle, { marginTop: 1, fontSize: 11 }]}>{subtitle}</Text>
      )}
    </AnimatedPressable>
  );
};
'''

# =====================================================================
# 6. src/components/stat-badge.tsx
# =====================================================================
FILES["src/components/stat-badge.tsx"] = '''import React from 'react';
import { View, Text } from 'react-native';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';

interface StatBadgeProps {
  label: string;
  value: string | number;
  theme: AppTheme;
  highlight?: boolean;
}

export const StatBadge: React.FC<StatBadgeProps> = ({ label, value, theme, highlight }) => {
  const styles = createAppStyles(theme);
  return (
    <View style={styles.statCard}>
      <Text style={[styles.statValue, highlight ? { color: theme.colors.actionYellow } : null]}>
        {value}
      </Text>
      <Text style={styles.statLabel}>{label}</Text>
    </View>
  );
};
'''

# =====================================================================
# 7. src/components/teleprompter.tsx
# =====================================================================
FILES["src/components/teleprompter.tsx"] = '''import React, { useEffect } from 'react';
import { View, Text, Pressable } from 'react-native';
import Animated, { useSharedValue, useAnimatedStyle, withRepeat, withTiming } from 'react-native-reanimated';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';
import { TurboTier } from '../types/game';

interface TeleprompterProps {
  words: string[];
  activeWordIndex: number;
  inputBuffer: string;
  turboTier: TurboTier;
  theme: AppTheme;
  onPressArea?: () => void;
}

export const Teleprompter: React.FC<TeleprompterProps> = ({
  words,
  activeWordIndex,
  inputBuffer,
  turboTier,
  theme,
  onPressArea,
}) => {
  const styles = createAppStyles(theme);
  const caretOpacity = useSharedValue(1);

  useEffect(() => {
    caretOpacity.value = withRepeat(
      withTiming(0, { duration: 500 }),
      -1,
      true
    );
  }, []);

  const animatedCaretStyle = useAnimatedStyle(() => ({
    opacity: caretOpacity.value,
  }));

  const activeDeck = words.slice(activeWordIndex, activeWordIndex + 4);
  const previewDeck = words.slice(activeWordIndex + 4, activeWordIndex + 10);
  const activeWord = words[activeWordIndex] || '';

  const getBorderColor = () => {
    switch (turboTier) {
      case 'star': return theme.colors.turboStar;
      case 'ultra': return theme.colors.turboUltra;
      case 'super': return theme.colors.turboSuper;
      case 'mini': return theme.colors.turboMini;
      default: return theme.colors.border;
    }
  };

  return (
    <Pressable onPress={onPressArea} style={[styles.teleprompterContainer, { borderColor: getBorderColor() }]}>
      <View style={styles.activeDeckRow}>
        <View style={[styles.wordBox, styles.wordBoxCurrent]}>
          {activeWord.split('').map((char, cIdx) => {
            let charStyle = [styles.charFont, styles.charMuted];
            const isCaretHere = cIdx === inputBuffer.length;

            if (cIdx < inputBuffer.length) {
              const isMatch = inputBuffer[cIdx] === char;
              charStyle = [styles.charFont, isMatch ? styles.charCorrect : styles.charError];
            }

            return (
              <React.Fragment key={`char-${cIdx}`}>
                {isCaretHere && <Animated.View style={[styles.caret, animatedCaretStyle]} />}
                <Text style={charStyle}>{char}</Text>
              </React.Fragment>
            );
          })}
          {inputBuffer.length >= activeWord.length && (
            <Animated.View style={[styles.caret, animatedCaretStyle]} />
          )}
        </View>

        {activeDeck.slice(1).map((w, wIdx) => (
          <View key={`active-w-${wIdx}`} style={styles.wordBox}>
            <Text style={[styles.charFont, styles.charMuted]}>{w}</Text>
          </View>
        ))}
      </View>

      <View style={styles.previewDeckRow}>
        {previewDeck.map((w, pIdx) => (
          <Text
            key={`prev-w-${pIdx}`}
            style={[styles.charFont, styles.charMuted, { fontSize: 18 }]}
          >
            {w}
          </Text>
        ))}
      </View>
    </Pressable>
  );
};
'''

# =====================================================================
# 8. src/components/turbo-meter.tsx
# =====================================================================
FILES["src/components/turbo-meter.tsx"] = '''import React from 'react';
import { View, Text } from 'react-native';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';
import { TurboTier } from '../types/game';

interface TurboMeterProps {
  streak: number;
  tier: TurboTier;
  theme: AppTheme;
}

export const TurboMeter: React.FC<TurboMeterProps> = ({ streak, tier, theme }) => {
  const styles = createAppStyles(theme);

  const getTierInfo = () => {
    switch (tier) {
      case 'star':
        return { label: '⭐ STAR POWER (5.0x)', color: theme.colors.turboStar, progress: 1.0 };
      case 'ultra':
        return { label: '🍄 ULTRA-TURBO (3.0x)', color: theme.colors.turboUltra, progress: Math.min(streak / 40, 1) };
      case 'super':
        return { label: '🔥 SUPER-TURBO (2.0x)', color: theme.colors.turboSuper, progress: Math.min(streak / 25, 1) };
      case 'mini':
        return { label: '⚡ MINI-TURBO (1.5x)', color: theme.colors.turboMini, progress: Math.min(streak / 15, 1) };
      default:
        return { label: '🏎️ COMBO CHARGER', color: theme.colors.textSecondary, progress: Math.min(streak / 8, 1) };
    }
  };

  const { label, color, progress } = getTierInfo();

  return (
    <View style={styles.turboMeterContainer}>
      <View style={styles.rowBetween}>
        <Text style={[styles.statLabel, { fontSize: 11, color }]}>{label}</Text>
        <Text style={[styles.statValue, { fontSize: 12, color }]}>{streak} STREAK</Text>
      </View>
      <View style={styles.turboTrack}>
        <View style={[styles.turboFill, { width: `${progress * 100}%`, backgroundColor: color }]} />
      </View>
    </View>
  );
};
'''

# =====================================================================
# 9. src/components/fever-bar.tsx
# =====================================================================
FILES["src/components/fever-bar.tsx"] = '''import React, { useEffect } from 'react';
import { View, Text } from 'react-native';
import Animated, { useSharedValue, useAnimatedStyle, withSpring } from 'react-native-reanimated';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';

interface FeverBarProps {
  streak: number;
  multiplier: number;
  theme: AppTheme;
}

export const FeverBar: React.FC<FeverBarProps> = ({ streak, multiplier, theme }) => {
  const styles = createAppStyles(theme);
  const progress = useSharedValue(0);

  useEffect(() => {
    const capped = Math.min(streak / 35, 1.0);
    progress.value = withSpring(capped, { damping: 15, stiffness: 200 });
  }, [streak]);

  const getMultiplierColor = () => {
    if (multiplier >= 5.0) return theme.colors.feverFire;
    if (multiplier >= 3.0) return theme.colors.feverGold;
    if (multiplier >= 1.5) return theme.colors.correct;
    return theme.colors.borderHighlight;
  };

  const animatedFillStyle = useAnimatedStyle(() => ({
    width: `${progress.value * 100}%`,
    backgroundColor: getMultiplierColor(),
  }));

  return (
    <View style={{ gap: 5, marginVertical: theme.spacing.xs }}>
      <View style={styles.rowBetween}>
        <Text style={[styles.statLabel, { color: theme.colors.textPrimary, fontSize: 11 }]}>
          COMBO STREAK: {streak}
        </Text>
        <View
          style={[
            styles.multiplierBadge,
            { borderColor: getMultiplierColor(), backgroundColor: theme.colors.surface },
          ]}
        >
          <Text style={[styles.multiplierText, { color: getMultiplierColor() }]}>
            {multiplier.toFixed(1)}x {multiplier >= 5.0 ? '🔥 JACKPOT FEVER' : ''}
          </Text>
        </View>
      </View>
      <View style={styles.feverBarTrack}>
        <Animated.View style={[styles.feverBarFill, animatedFillStyle]} />
      </View>
    </View>
  );
};
'''

# =====================================================================
# 10. src/components/thumb-gauge.tsx
# =====================================================================
FILES["src/components/thumb-gauge.tsx"] = '''import React from 'react';
import { View, Text } from 'react-native';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';

interface ThumbGaugeProps {
  leftRatio: number;
  rightRatio: number;
  theme: AppTheme;
}

export const ThumbGauge: React.FC<ThumbGaugeProps> = ({ leftRatio, rightRatio, theme }) => {
  const styles = createAppStyles(theme);

  return (
    <View style={{ marginVertical: theme.spacing.xs }}>
      <View style={styles.rowBetween}>
        <Text style={[styles.statLabel, { fontSize: 10, color: theme.colors.actionBlue }]}>
          Left Thumb: {leftRatio}%
        </Text>
        <Text style={[styles.statLabel, { color: theme.colors.textSecondary, fontSize: 10 }]}>
          Ergonomic Workload Split
        </Text>
        <Text style={[styles.statLabel, { fontSize: 10, color: theme.colors.actionYellow }]}>
          Right Thumb: {rightRatio}%
        </Text>
      </View>
      <View style={styles.thumbBarTrack}>
        <View style={[styles.thumbBarLeft, { width: `${leftRatio}%` }]} />
        <View style={[styles.thumbBarRight, { width: `${rightRatio}%` }]} />
      </View>
    </View>
  );
};
'''

# =====================================================================
# 11. src/components/speed-graph.tsx
# =====================================================================
FILES["src/components/speed-graph.tsx"] = '''import React from 'react';
import { View, Text } from 'react-native';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';
import { RunSummary } from '../types/game';

interface SpeedGraphProps {
  history: RunSummary[];
  theme: AppTheme;
}

export const SpeedGraph: React.FC<SpeedGraphProps> = ({ history, theme }) => {
  const styles = createAppStyles(theme);

  if (history.length === 0) {
    return (
      <View style={styles.compactCard}>
        <Text style={[styles.headerSubtitle, { textAlign: 'center', marginVertical: 6, fontSize: 12 }]}>
          🚀 Complete your first 6-line challenge to unlock your speed graph!
        </Text>
      </View>
    );
  }

  const displayRuns = [...history].slice(0, 8).reverse();
  const maxWpm = Math.max(...displayRuns.map((r) => r.wpm), 70);
  const avgWpm = Math.round(displayRuns.reduce((acc, r) => acc + r.wpm, 0) / displayRuns.length);

  return (
    <View style={styles.compactCard}>
      <View style={styles.rowBetween}>
        <Text style={[styles.statLabel, { fontSize: 11, color: theme.colors.textPrimary }]}>
          SPEED PROGRESSION ({displayRuns.length} RUNS)
        </Text>
        <Text style={[styles.statValue, { fontSize: 12, color: theme.colors.actionYellow }]}>
          AVG {avgWpm} WPM
        </Text>
      </View>

      <View style={{ height: 75, flexDirection: 'row', alignItems: 'flex-end', gap: 6, marginTop: 8 }}>
        {displayRuns.map((run, idx) => {
          const barHeight = Math.max(14, (run.wpm / maxWpm) * 58);
          const isTopScore = run.wpm === maxWpm;

          return (
            <View key={`graph-run-${idx}`} style={{ flex: 1, alignItems: 'center', height: '100%', justifyContent: 'flex-end' }}>
              <Text style={{ fontSize: 9, fontWeight: '800', color: theme.colors.textSecondary, marginBottom: 2 }}>
                {run.wpm}
              </Text>
              <View
                style={{
                  width: '80%',
                  height: barHeight,
                  backgroundColor: isTopScore ? theme.colors.actionYellow : theme.colors.primaryBtn,
                  borderRadius: 4,
                  borderBottomWidth: 2,
                  borderBottomColor: isTopScore ? theme.colors.actionYellowShadow : theme.colors.primaryBtnShadow,
                }}
              />
              <Text style={{ fontSize: 8, fontWeight: '700', color: theme.colors.textMuted, marginTop: 2 }}>
                #{idx + 1}
              </Text>
            </View>
          );
        })}
      </View>
    </View>
  );
};
'''

# =====================================================================
# 12. src/components/benchmark-card.tsx
# =====================================================================
FILES["src/components/benchmark-card.tsx"] = '''import React from 'react';
import { View, Text } from 'react-native';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';

interface BenchmarkCardProps {
  bestWpm: number;
  theme: AppTheme;
}

const TIERS = [
  { min: 0, max: 35, emoji: '🐢', name: 'Casual Texter', desc: 'Standard smartphone pace' },
  { min: 36, max: 55, emoji: '🐇', name: 'Swift Typist', desc: 'Global human average' },
  { min: 56, max: 75, emoji: '🦊', name: 'Pro Velocity', desc: 'Writer & developer pace' },
  { min: 76, max: 95, emoji: '⚡', name: 'Lightning Master', desc: 'Top 5% speedster' },
  { min: 96, max: 999, emoji: '⭐', name: 'Mythic God', desc: 'Top 1% Esports typist' },
];

export const BenchmarkCard: React.FC<BenchmarkCardProps> = ({ bestWpm, theme }) => {
  const styles = createAppStyles(theme);
  const currentTier = TIERS.find((t) => bestWpm >= t.min && bestWpm <= t.max) || TIERS[0];

  return (
    <View style={styles.compactCard}>
      <View style={styles.rowBetween}>
        <View>
          <Text style={[styles.statLabel, { color: theme.colors.textPrimary, fontSize: 11 }]}>
            GLOBAL TYPIST BENCHMARK
          </Text>
          <Text style={[styles.headerSubtitle, { fontSize: 11 }]}>
            Where your velocity ranks in the real world
          </Text>
        </View>

        <View
          style={[
            styles.toggleBadge,
            {
              borderColor: theme.colors.actionYellow,
              backgroundColor: theme.isDark ? '#262013' : '#FFF9E6',
              paddingVertical: 3,
              paddingHorizontal: 8,
            },
          ]}
        >
          <Text style={[styles.toggleBadgeText, { color: theme.colors.actionYellow, fontWeight: '900', fontSize: 11 }]}>
            {currentTier.emoji} {currentTier.name.toUpperCase()}
          </Text>
        </View>
      </View>

      <View style={{ marginTop: 8, gap: 5 }}>
        {TIERS.map((tier) => {
          const isActive = bestWpm >= tier.min && bestWpm <= tier.max;
          return (
            <View
              key={tier.name}
              style={[
                styles.rowBetween,
                {
                  paddingVertical: 4,
                  paddingHorizontal: 8,
                  borderRadius: 6,
                  backgroundColor: isActive
                    ? theme.isDark ? '#222D46' : '#EDE9DC'
                    : 'transparent',
                },
              ]}
            >
              <View style={{ flexDirection: 'row', alignItems: 'center', gap: 6 }}>
                <Text style={{ fontSize: 13 }}>{tier.emoji}</Text>
                <Text
                  style={{
                    fontSize: 11,
                    fontWeight: isActive ? '900' : '700',
                    color: isActive ? theme.colors.textPrimary : theme.colors.textSecondary,
                  }}
                >
                  {tier.name} ({tier.min === 0 ? '<35' : tier.max === 999 ? '96+' : `${tier.min}-${tier.max}`} WPM)
                </Text>
              </View>

              <Text style={{ fontSize: 10, fontWeight: '600', color: theme.colors.textMuted }}>
                {tier.desc}
              </Text>
            </View>
          );
        })}
      </View>
    </View>
  );
};
'''

# =====================================================================
# 13. src/components/results-modal.tsx
# =====================================================================
FILES["src/components/results-modal.tsx"] = '''import React from 'react';
import { View, Text } from 'react-native';
import Animated, { useSharedValue, useAnimatedStyle, withSpring } from 'react-native-reanimated';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';
import { Button } from './button';
import { StatBadge } from './stat-badge';
import { ThumbGauge } from './thumb-gauge';
import { RunSummary } from '../types/game';

interface ResultsModalProps {
  summary: RunSummary;
  onNext: () => void;
  onHome: () => void;
  theme: AppTheme;
}

export const ResultsModal: React.FC<ResultsModalProps> = ({
  summary,
  onNext,
  onHome,
  theme,
}) => {
  const styles = createAppStyles(theme);
  const scale = useSharedValue(0.85);

  React.useEffect(() => {
    scale.value = withSpring(1, { damping: 14, stiffness: 220 });
  }, []);

  const animModalStyle = useAnimatedStyle(() => ({
    transform: [{ scale: scale.value }],
  }));

  let stars = '⭐';
  if (summary.wpm >= 60 && summary.accuracy >= 94) stars = '⭐⭐⭐';
  else if (summary.wpm >= 40 && summary.accuracy >= 88) stars = '⭐⭐';

  return (
    <View style={styles.modalBackdrop}>
      <Animated.View style={[styles.modalCard, animModalStyle]}>
        <Text style={{ fontSize: 44, marginBottom: 2 }}>{stars}</Text>

        <View
          style={[
            styles.toggleBadge,
            {
              borderColor: theme.colors.actionYellow,
              backgroundColor: theme.isDark ? '#262013' : '#FFF9E6',
              marginBottom: 8,
            },
          ]}
        >
          <Text style={[styles.toggleBadgeText, { color: theme.colors.actionYellow, fontWeight: '900' }]}>
            +{summary.xpEarned} XP GAINED! 💎
          </Text>
        </View>

        <Text style={styles.headerTitle}>SPRINT COMPLETE!</Text>
        <Text style={[styles.headerSubtitle, { textAlign: 'center', marginBottom: 12 }]}>
          {summary.bookTitle} • 6 Lines Mastered
        </Text>

        <View style={styles.statGrid}>
          <StatBadge label="Speed" value={`${summary.wpm} WPM`} theme={theme} highlight />
          <StatBadge label="Accuracy" value={`${summary.accuracy}%`} theme={theme} />
          <StatBadge label="Max Streak" value={`${summary.maxStreak}x`} theme={theme} />
        </View>

        <View style={styles.statGrid}>
          <StatBadge label="Raw CPM" value={`${summary.rawCpm}`} theme={theme} />
          <StatBadge label="Peak Burst" value={`${summary.peakBurstWpm}`} theme={theme} />
          <StatBadge label="Duration" value={`${summary.duration}s`} theme={theme} />
        </View>

        <View style={{ width: '100%', marginVertical: 4 }}>
          <ThumbGauge
            leftRatio={summary.leftThumbRatio}
            rightRatio={summary.rightThumbRatio}
            theme={theme}
          />
        </View>

        <View style={{ width: '100%', gap: 8, marginTop: 12 }}>
          <Button
            label="⚡ NEXT 6-LINE PASSAGE"
            variant="primary"
            onPress={onNext}
            theme={theme}
            style={{ minHeight: 52 }}
          />
          <Button
            label="🏠 DASHBOARD"
            variant="secondary"
            onPress={onHome}
            theme={theme}
          />
        </View>
      </Animated.View>
    </View>
  );
};
'''

# =====================================================================
# 14. src/store/profile-store.ts
# =====================================================================
FILES["src/store/profile-store.ts"] = '''import { create } from 'zustand';
import { ThemeMode, CorpusBook, RunSummary } from '../types/game';
import { playfulAudio } from '../engine/audio';

interface ProfileState {
  themeMode: ThemeMode;
  selectedBook: CorpusBook;
  includePunctuation: boolean;
  strictCaps: boolean;
  soundEnabled: boolean;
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
  toggleSound: () => void;
  dismissWelcome: () => void;
  openWelcome: () => void;
  recordRun: (summary: RunSummary) => void;
}

export const useProfileStore = create<ProfileState>((set) => ({
  themeMode: 'dark',
  selectedBook: 'sherlock',
  includePunctuation: true,
  strictCaps: true,
  soundEnabled: true,
  totalXp: 150,
  bestWpm: 0,
  averageAccuracy: 100,
  totalWordsTyped: 0,
  hasSeenWelcome: false,
  showWelcome: false,
  history: [],

  toggleTheme: () =>
    set((state) => ({ themeMode: state.themeMode === 'dark' ? 'light' : 'dark' })),

  setBook: (book) => set({ selectedBook: book }),

  togglePunctuation: () =>
    set((state) => ({ includePunctuation: !state.includePunctuation })),

  toggleStrictCaps: () =>
    set((state) => ({ strictCaps: !state.strictCaps })),

  toggleSound: () =>
    set((state) => {
      const next = !state.soundEnabled;
      playfulAudio.setMuted(!next);
      return { soundEnabled: next };
    }),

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
'''

# =====================================================================
# 15. src/store/game-store.ts
# =====================================================================
FILES["src/store/game-store.ts"] = '''import { create } from 'zustand';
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
          }, 1500);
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
'''

# =====================================================================
# 16. app/index.tsx (Unified Full App Screen)
# =====================================================================
FILES["app/index.tsx"] = '''import React, { useEffect, useRef, useState } from 'react';
import {
  View,
  Text,
  TextInput,
  ScrollView,
  Pressable,
  KeyboardAvoidingView,
  Platform,
} from 'react-native';
import { darkTheme, lightTheme } from '../src/styles/theme';
import { createAppStyles } from '../src/styles/styles';
import { useProfileStore } from '../src/store/profile-store';
import { useGameStore } from '../src/store/game-store';
import { Button } from '../src/components/button';
import { StatBadge } from '../src/components/stat-badge';
import { Teleprompter } from '../src/components/teleprompter';
import { TurboMeter } from '../src/components/turbo-meter';
import { ThumbGauge } from '../src/components/thumb-gauge';
import { SpeedGraph } from '../src/components/speed-graph';
import { BenchmarkCard } from '../src/components/benchmark-card';
import { ResultsModal } from '../src/components/results-modal';
import { WelcomeModal } from '../src/components/welcome-modal';
import { ConfettiCannon } from '../src/components/confetti';
import { CorpusBook } from '../src/types/game';

const BOOKS: { id: CorpusBook; title: string; icon: string }[] = [
  { id: 'sherlock', title: 'Sherlock Holmes', icon: '🕵️' },
  { id: 'alice', title: 'Alice in Wonderland', icon: '🐇' },
  { id: 'aurelius', title: 'Marcus Aurelius', icon: '🏛️' },
  { id: 'frankenstein', title: 'Frankenstein', icon: '⚡' },
  { id: 'pride_prejudice', title: 'Pride & Prejudice', icon: '📜' },
  { id: 'dracula', title: 'Dracula', icon: '🧛' },
  { id: 'verne', title: '20,000 Leagues', icon: '🌊' },
];

export default function GameScreen() {
  const {
    themeMode,
    selectedBook,
    includePunctuation,
    strictCaps,
    soundEnabled,
    totalXp,
    bestWpm,
    history,
    showWelcome,
    toggleTheme,
    setBook,
    togglePunctuation,
    toggleStrictCaps,
    toggleSound,
    dismissWelcome,
  } = useProfileStore();

  const theme = themeMode === 'dark' ? darkTheme : lightTheme;
  const styles = createAppStyles(theme);

  const {
    status,
    words,
    wordIndex,
    inputBuffer,
    streak,
    turboTier,
    wpm,
    accuracy,
    timeElapsed,
    activePowerupText,
    lastSummary,
    startNewChallenge,
    handleInput,
    tickTimer,
    resetGame,
  } = useGameStore();

  const inputRef = useRef<TextInput>(null);
  const [isInputFocused, setIsInputFocused] = useState(false);

  // Timer Tick Loop
  useEffect(() => {
    let interval: NodeJS.Timeout | null = null;
    if (status === 'running') {
      interval = setInterval(() => {
        tickTimer();
      }, 1000);
    }
    return () => {
      if (interval) clearInterval(interval);
    };
  }, [status]);

  // Keep input focused during challenge
  const focusInput = () => {
    inputRef.current?.focus();
  };

  const handleStart = () => {
    startNewChallenge();
    setTimeout(() => {
      focusInput();
    }, 80);
  };

  return (
    <KeyboardAvoidingView
      behavior={Platform.OS === 'ios' ? 'padding' : undefined}
      style={styles.screenWrapper}
    >
      <ScrollView
        contentContainerStyle={styles.screenContainer}
        keyboardShouldPersistTaps="handled"
      >
        {/* Floating Turbo Powerup Toast */}
        {activePowerupText && (
          <View
            style={[
              styles.powerupToast,
              {
                backgroundColor: theme.colors.actionYellow,
                borderColor: theme.colors.actionYellowShadow,
              },
            ]}
          >
            <Text style={[styles.powerupToastText, { color: '#000000' }]}>
              {activePowerupText}
            </Text>
          </View>
        )}

        {/* 1. TOP HEADER & SETTINGS BAR */}
        <View style={styles.rowBetween}>
          <View>
            <Text style={styles.headerTitle}>THUMBY 🏎️</Text>
            <Text style={styles.headerSubtitle}>
              {totalXp} XP • Dual-Thumb Velocity Sprint
            </Text>
          </View>

          <View style={{ flexDirection: 'row', gap: 6 }}>
            <Pressable
              onPress={toggleSound}
              style={[
                styles.toggleBadge,
                soundEnabled ? styles.toggleBadgeActive : null,
              ]}
            >
              <Text
                style={[
                  styles.toggleBadgeText,
                  soundEnabled ? styles.toggleBadgeTextActive : null,
                ]}
              >
                {soundEnabled ? '🔊 SFX' : '🔇 MUTED'}
              </Text>
            </Pressable>

            <Pressable onPress={toggleTheme} style={styles.toggleBadge}>
              <Text style={styles.toggleBadgeText}>
                {themeMode === 'dark' ? '☀️' : '🌙'}
              </Text>
            </Pressable>
          </View>
        </View>

        {/* 2. BOOK HORIZONTAL SELECTOR */}
        <ScrollView
          horizontal
          showsHorizontalScrollIndicator={false}
          contentContainerStyle={{ gap: 8, marginVertical: 8 }}
        >
          {BOOKS.map((b) => {
            const isSelected = selectedBook === b.id;
            return (
              <Pressable
                key={b.id}
                onPress={() => {
                  if (status !== 'running') setBook(b.id);
                }}
                style={[
                  styles.toggleBadge,
                  isSelected ? styles.toggleBadgeActive : null,
                ]}
              >
                <Text
                  style={[
                    styles.toggleBadgeText,
                    isSelected ? styles.toggleBadgeTextActive : null,
                  ]}
                >
                  {b.icon} {b.title}
                </Text>
              </Pressable>
            );
          })}
        </ScrollView>

        {/* 3. SETTINGS TOGGLES (Punctuation & Caps) */}
        <View style={styles.toggleControlBar}>
          <Pressable
            onPress={togglePunctuation}
            disabled={status === 'running'}
            style={[
              styles.toggleBadge,
              includePunctuation ? styles.toggleBadgeActive : null,
            ]}
          >
            <Text
              style={[
                styles.toggleBadgeText,
                includePunctuation ? styles.toggleBadgeTextActive : null,
              ]}
            >
              Punctuation: {includePunctuation ? 'ON' : 'OFF'}
            </Text>
          </Pressable>

          <Pressable
            onPress={toggleStrictCaps}
            disabled={status === 'running'}
            style={[
              styles.toggleBadge,
              strictCaps ? styles.toggleBadgeActive : null,
            ]}
          >
            <Text
              style={[
                styles.toggleBadgeText,
                strictCaps ? styles.toggleBadgeTextActive : null,
              ]}
            >
              Caps: {strictCaps ? 'ON' : 'OFF'}
            </Text>
          </Pressable>
        </View>

        {/* 4. REAL-TIME STATS HUD */}
        <View style={styles.statGrid}>
          <StatBadge label="Speed" value={`${wpm} WPM`} theme={theme} highlight />
          <StatBadge label="Streak" value={`${streak}x`} theme={theme} />
          <StatBadge label="Accuracy" value={`${accuracy}%`} theme={theme} />
          <StatBadge label="Timer" value={`${timeElapsed}s`} theme={theme} />
        </View>

        {/* 5. TURBO DRIFT METER */}
        <TurboMeter streak={streak} tier={turboTier} theme={theme} />

        {/* 6. TELEPROMPTER ARENA */}
        <View style={{ position: 'relative' }}>
          {status === 'idle' ? (
            <View style={styles.teleprompterContainer}>
              <Text style={{ fontSize: 36, marginBottom: 8 }}>📖</Text>
              <Text style={[styles.headerTitle, { fontSize: 20 }]}>
                Ready for a 6-Line Sprint?
              </Text>
              <Text
                style={[
                  styles.headerSubtitle,
                  { textAlign: 'center', maxWidth: 380, marginVertical: 8 },
                ]}
              >
                Hold clean streaks to spark Mini-Turbos and Star Power! Tap below to start.
              </Text>
              <Button
                label="START SPRINT 🚀"
                variant="primary"
                onPress={handleStart}
                theme={theme}
                style={{ width: 220, marginTop: 6 }}
              />
            </View>
          ) : (
            <>
              <Teleprompter
                words={words}
                activeWordIndex={wordIndex}
                inputBuffer={inputBuffer}
                turboTier={turboTier}
                theme={theme}
                onPressArea={focusInput}
              />

              {!isInputFocused && status === 'running' && (
                <Pressable onPress={focusInput} style={styles.focusOverlay}>
                  <Text style={styles.focusText}>⌨️ TAP TO RESUME TYPING</Text>
                </Pressable>
              )}
            </>
          )}

          {/* Hidden Active Keyboard Input */}
          <TextInput
            ref={inputRef}
            value={inputBuffer}
            onChangeText={handleInput}
            onFocus={() => setIsInputFocused(true)}
            onBlur={() => setIsInputFocused(false)}
            autoCapitalize="none"
            autoCorrect={false}
            spellCheck={false}
            style={{
              position: 'absolute',
              top: 0,
              left: 0,
              width: 1,
              height: 1,
              opacity: 0.01,
            }}
          />
        </View>

        {/* 7. PROGRESSION GRAPH & BENCHMARK LADDER */}
        <SpeedGraph history={history} theme={theme} />
        <BenchmarkCard bestWpm={bestWpm} theme={theme} />

        {/* 8. CONTROLS FOOTER */}
        {status === 'running' && (
          <View style={{ marginTop: 10 }}>
            <Button
              label="RESET RUN ↺"
              variant="secondary"
              onPress={resetGame}
              theme={theme}
            />
          </View>
        )}
      </ScrollView>

      {/* CONFETTI & RESULTS MODAL */}
      {status === 'finished' && lastSummary && (
        <>
          <ConfettiCannon />
          <ResultsModal
            summary={lastSummary}
            onNext={handleStart}
            onHome={resetGame}
            theme={theme}
          />
        </>
      )}

      {/* WELCOME ONBOARDING */}
      <WelcomeModal
        visible={showWelcome}
        onDismiss={dismissWelcome}
        theme={theme}
      />
    </KeyboardAvoidingView>
  );
}
'''

def main():
    print("🚀 Overhauling Thumby codebase...")
    for filepath, content in FILES.items():
        dirname = os.path.dirname(filepath)
        if dirname and not os.path.exists(dirname):
            os.makedirs(dirname, exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"  ✓ Updated {filepath}")
    print("\n✨ Done! All files updated. Start your dev server with `npx expo start` to test.")

if __name__ == "__main__":
    main()
