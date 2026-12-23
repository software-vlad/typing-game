#!/usr/bin/env python3
"""
THUMBY 7.0 - Papercraft Dual-Thumb Typing Adventure
Features: Welcome Tour, WPM Global Ladder, Compact Telemetry, Deep Public Corpus & Duolingo 3D UI
"""

import os
import sys
import json
import subprocess

# -----------------------------------------------------------------------------
# 1. NATIVE CONFIGURATIONS
# -----------------------------------------------------------------------------
PACKAGE_JSON = {
    "name": "thumby",
    "version": "7.0.0",
    "main": "expo-router/entry",
    "scripts": {
        "start": "expo start",
        "android": "expo start --android",
        "ios": "expo start --ios",
        "web": "expo start --web"
    },
    "dependencies": {
        "@expo/metro-runtime": "~4.0.1",
        "expo": "~52.0.37",
        "expo-asset": "~11.0.4",
        "expo-av": "~15.0.2",
        "expo-constants": "~17.0.7",
        "expo-font": "~13.0.4",
        "expo-haptics": "~14.0.1",
        "expo-linking": "~7.0.5",
        "expo-router": "~4.0.17",
        "expo-status-bar": "~2.0.1",
        "query-string": "^7.1.3",
        "react": "18.3.1",
        "react-dom": "18.3.1",
        "react-native": "0.76.9",
        "react-native-reanimated": "~3.16.1",
        "react-native-safe-area-context": "4.12.0",
        "react-native-screens": "~4.4.0",
        "react-native-web": "~0.19.13",
        "zustand": "^5.0.0"
    },
    "devDependencies": {
        "@babel/core": "^7.20.0",
        "@types/react": "~18.3.12",
        "typescript": "^5.3.3"
    },
    "private": True
}

APP_JSON = {
    "expo": {
        "name": "Thumby",
        "slug": "thumby",
        "version": "7.0.0",
        "orientation": "default",
        "userInterfaceStyle": "automatic",
        "newArchEnabled": True,
        "scheme": "thumby",
        "plugins": [
            "expo-router",
            "expo-font",
            "expo-asset"
        ],
        "web": {
            "bundler": "metro"
        }
    }
}

TSCONFIG_JSON = {
    "extends": "expo/tsconfig.base",
    "compilerOptions": {
        "strict": True,
        "baseUrl": ".",
        "paths": {
            "@/*": ["src/*"]
        }
    },
    "include": [
        "**/*.ts",
        "**/*.tsx",
        ".expo/types/**/*.ts",
        "expo-env.d.ts"
    ]
}

# -----------------------------------------------------------------------------
# 2. SOURCE CODE FILES
# -----------------------------------------------------------------------------
FILES = {
    "babel.config.js": """module.exports = function (api) {
  api.cache(true);
  return {
    presets: ['babel-preset-expo'],
    plugins: ['react-native-reanimated/plugin'],
  };
};""",

    # -------------------------------------------------------------------------
    # TYPES
    # -------------------------------------------------------------------------
    "src/types/game.ts": """export type CorpusBook =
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
""",

    # -------------------------------------------------------------------------
    # THEME (Warm Vanilla Paper & Cozy Blueberry Night)
    # -------------------------------------------------------------------------
    "src/styles/theme.ts": """export interface AppTheme {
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
    background: '#121624',        // Cozy Blueberry Navy
    surface: '#1A2236',           // Smooth Pebble Card
    surfaceElevated: '#242F4A',
    border: '#2A3756',
    borderHighlight: '#435682',
    textPrimary: '#FFFFFF',
    textSecondary: '#9CB0D4',
    textMuted: '#607299',

    primaryBtn: '#58CC02',        // Duolingo Lime
    primaryBtnShadow: '#46A302',
    secondaryBtn: '#242F4A',
    secondaryBtnShadow: '#182032',
    actionYellow: '#FFC800',      // Sunshine Gold
    actionYellowShadow: '#E59B00',
    actionBlue: '#1CB0F6',        // Sky Cyan
    actionBlueShadow: '#1495D4',

    correct: '#58CC02',
    error: '#FF4B72',
    errorBackground: 'rgba(255, 75, 114, 0.22)',
    cursor: '#FFC800',

    turboMini: '#1CB0F6',
    turboSuper: '#FF9600',
    turboUltra: '#CE82FF',
    turboStar: '#FFD700',

    teleprompterBg: '#161C2C',
    teleprompterActiveRow: '#212A42',
    gaugeTrack: '#222C44',
    modalOverlay: 'rgba(10, 13, 22, 0.88)',
  },
  spacing: { xs: 6, sm: 10, md: 18, lg: 26, xl: 36 },
  radius: { xs: 8, sm: 14, md: 22, lg: 28, pill: 9999 },
};

export const lightTheme: AppTheme = {
  isDark: false,
  colors: {
    background: '#F8F6EE',        // Warm Vanilla Cardstock
    surface: '#FFFFFF',
    surfaceElevated: '#F0ECE0',
    border: '#E3DDD0',
    borderHighlight: '#C4BCAE',
    textPrimary: '#1E2433',       // Friendly Charcoal Ink
    textSecondary: '#6A7690',
    textMuted: '#9FAABF',

    primaryBtn: '#58CC02',
    primaryBtnShadow: '#46A302',
    secondaryBtn: '#FFFFFF',
    secondaryBtnShadow: '#DAD3C4',
    actionYellow: '#FFC800',
    actionYellowShadow: '#E59B00',
    actionBlue: '#1CB0F6',
    actionBlueShadow: '#1495D4',

    correct: '#28A745',
    error: '#EA2B2B',
    errorBackground: 'rgba(234, 43, 43, 0.12)',
    cursor: '#FF9600',

    turboMini: '#0EA5E9',
    turboSuper: '#F97316',
    turboUltra: '#A855F7',
    turboStar: '#EAB308',

    teleprompterBg: '#FFFFFF',
    teleprompterActiveRow: '#F4F0E6',
    gaugeTrack: '#E4DDD0',
    modalOverlay: 'rgba(30, 36, 51, 0.70)',
  },
  spacing: { xs: 6, sm: 10, md: 18, lg: 26, xl: 36 },
  radius: { xs: 8, sm: 14, md: 22, lg: 28, pill: 9999 },
};
""",

    # -------------------------------------------------------------------------
    # STYLES
    # -------------------------------------------------------------------------
    "src/styles/styles.ts": """import { StyleSheet, Platform } from 'react-native';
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
      maxWidth: 880,
      paddingHorizontal: theme.spacing.md,
      justifyContent: 'space-between',
    },
    rowBetween: {
      flexDirection: 'row',
      justifyContent: 'space-between',
      alignItems: 'center',
    },
    headerTitle: {
      fontSize: 28,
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

    // Circly Cut-Paper Teleprompter
    teleprompterContainer: {
      backgroundColor: theme.colors.teleprompterBg,
      borderColor: theme.colors.border,
      borderWidth: 2.5,
      borderBottomWidth: 6,
      borderRadius: theme.radius.lg,
      paddingVertical: theme.spacing.xl,
      paddingHorizontal: theme.spacing.lg,
      minHeight: 260,
      justifyContent: 'center',
      alignItems: 'center',
      marginVertical: theme.spacing.md,
      position: 'relative',
    },
    activeDeckRow: {
      flexDirection: 'row',
      flexWrap: 'wrap',
      justifyContent: 'center',
      alignItems: 'center',
      gap: 12,
      minHeight: 70,
    },
    previewDeckRow: {
      flexDirection: 'row',
      flexWrap: 'wrap',
      justifyContent: 'center',
      alignItems: 'center',
      gap: 12,
      marginTop: 18,
      paddingTop: 16,
      borderTopWidth: 2,
      borderTopColor: theme.colors.border,
      opacity: 0.40,
    },
    wordBox: {
      flexDirection: 'row',
      alignItems: 'center',
      paddingVertical: 6,
      paddingHorizontal: 12,
      borderRadius: theme.radius.sm,
    },
    wordBoxCurrent: {
      backgroundColor: theme.colors.teleprompterActiveRow,
      borderBottomWidth: 3.5,
      borderBottomColor: theme.colors.actionYellow,
      borderRadius: theme.radius.sm,
    },
    charFont: {
      fontSize: isWebOrTablet ? 36 : 30,
      fontFamily: 'monospace',
      fontWeight: '900',
      letterSpacing: 0.6,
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
      height: isWebOrTablet ? 36 : 30,
      backgroundColor: theme.colors.cursor,
      borderRadius: 2,
      marginHorizontal: 1,
    },

    // Tactile 3D Duolingo Buttons
    button3DPrimary: {
      minHeight: 56,
      borderRadius: theme.radius.md,
      backgroundColor: theme.colors.primaryBtn,
      borderBottomWidth: 5,
      borderBottomColor: theme.colors.primaryBtnShadow,
      justifyContent: 'center',
      alignItems: 'center',
      paddingHorizontal: theme.spacing.lg,
    },
    button3DSecondary: {
      minHeight: 52,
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
      letterSpacing: 0.4,
      textTransform: 'uppercase',
    },

    // Chunky HUD Cards
    statGrid: {
      flexDirection: 'row',
      gap: 10,
      marginVertical: theme.spacing.xs,
    },
    statCard: {
      backgroundColor: theme.colors.surface,
      borderColor: theme.colors.border,
      borderWidth: 2,
      borderBottomWidth: 4,
      borderRadius: theme.radius.md,
      paddingVertical: 12,
      paddingHorizontal: 8,
      alignItems: 'center',
      flex: 1,
    },
    statValue: {
      fontSize: 22,
      fontWeight: '900',
      color: theme.colors.textPrimary,
      fontFamily: 'monospace',
    },
    statLabel: {
      fontSize: 10,
      fontWeight: '900',
      color: theme.colors.textSecondary,
      textTransform: 'uppercase',
      letterSpacing: 0.8,
      marginTop: 2,
    },

    // Pill Badges
    toggleControlBar: {
      flexDirection: 'row',
      justifyContent: 'center',
      gap: 8,
      marginVertical: theme.spacing.xs,
    },
    toggleBadge: {
      paddingHorizontal: 14,
      paddingVertical: 8,
      borderRadius: theme.radius.pill,
      borderColor: theme.colors.border,
      borderWidth: 2,
      borderBottomWidth: 3.5,
      backgroundColor: theme.colors.surface,
    },
    toggleBadgeActive: {
      borderColor: theme.colors.actionYellow,
      borderBottomColor: theme.colors.actionYellowShadow,
      backgroundColor: theme.isDark ? '#2A2518' : '#FFF9E6',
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

    // Modal Sheet Overlay
    modalBackdrop: {
      position: 'absolute',
      inset: 0,
      backgroundColor: theme.colors.modalOverlay,
      justifyContent: 'center',
      alignItems: 'center',
      zIndex: 1000,
      padding: theme.spacing.lg,
    },
    modalCard: {
      width: '100%',
      maxWidth: 520,
      backgroundColor: theme.colors.surface,
      borderColor: theme.colors.border,
      borderWidth: 2.5,
      borderBottomWidth: 7,
      borderRadius: theme.radius.lg,
      padding: theme.spacing.xl,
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
      top: 80,
      alignSelf: 'center',
      paddingHorizontal: 22,
      paddingVertical: 10,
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
      fontSize: 15,
      fontWeight: '900',
      letterSpacing: 1.0,
      textTransform: 'uppercase',
    },

    // Compact Graph & Ladder Cards
    compactCard: {
      backgroundColor: theme.colors.surface,
      borderColor: theme.colors.border,
      borderWidth: 2,
      borderBottomWidth: 4,
      borderRadius: theme.radius.md,
      padding: 14,
      marginVertical: 6,
    },

    focusOverlay: {
      position: 'absolute',
      inset: 0,
      backgroundColor: theme.isDark ? 'rgba(18, 22, 36, 0.94)' : 'rgba(248, 246, 238, 0.94)',
      justifyContent: 'center',
      alignItems: 'center',
      borderRadius: theme.radius.lg,
      zIndex: 10,
    },
    focusText: {
      fontSize: 15,
      fontWeight: '900',
      color: theme.colors.actionYellow,
      letterSpacing: 1.8,
      textTransform: 'uppercase',
    },
  });
};
""",

    # -------------------------------------------------------------------------
    # EXTENSIVE PUBLIC TEXT CORPUS (7 Classics with dozens of lines)
    # -------------------------------------------------------------------------
    "src/engine/corpus.ts": """import { SampledPassage, CorpusBook } from '../types/game';

interface CorpusSource {
  id: CorpusBook;
  title: string;
  author: string;
  lines: string[];
}

export const CORPUS: Record<CorpusBook, CorpusSource> = {
  sherlock: {
    id: 'sherlock',
    title: 'The Adventures of Sherlock Holmes',
    author: 'Arthur Conan Doyle',
    lines: [
      'To Sherlock Holmes she is always the woman.',
      'I have seldom heard him mention her under any other name.',
      'In his eyes she eclipses and predominates the whole of her sex.',
      'It was not that he felt any emotion akin to love for Irene Adler.',
      'All emotions, and that one particularly, were abhorrent to his cold precision.',
      'He was, I take it, the most perfect reasoning machine that the world has seen.',
      'Grit in a sensitive instrument, or a crack in a high-power lens, would not be more disturbing.',
      'Yet there was but one woman to him, and that woman was the late Irene Adler, of dubious memory.',
      'We had heard nothing of our client, but the morning papers were full of the tragedy.',
      'It was a cool autumn morning, and the wind blew briskly down Baker Street.',
      'You see, my dear Watson, but you do not observe.',
      'The distinction between seeing and observing is perfectly clear to my mind.',
      'A slow and heavy step was heard upon the stairs and in the passage.',
      'A man entered who could hardly have been less than six feet six inches in height.',
      'His dress was rich with a richness which would, in England, be looked upon as akin to bad taste.',
      'Heavy bands of astrakhan were slashed across the sleeves and fronts of his double-breasted coat.',
      'He held a broad-brimmed hat in his hand, while he wore across the upper part of his face a black vizard mask.',
      'Please take a seat, said Holmes. This is my friend and colleague, Dr. Watson.',
    ],
  },
  alice: {
    id: 'alice',
    title: "Alice's Adventures in Wonderland",
    author: 'Lewis Carroll',
    lines: [
      'Alice was beginning to get very tired of sitting by her sister on the bank.',
      'Once or twice she had peeped into the book her sister was reading.',
      'What is the use of a book, thought Alice, without pictures or conversations?',
      'So she was considering whether the pleasure of making a daisy-chain was worth the trouble.',
      'Suddenly a White Rabbit with pink eyes ran close by her.',
      'There was nothing so very remarkable in that; nor did Alice think it so very much out of the way.',
      'Oh dear! Oh dear! I shall be late! exclaimed the Rabbit, taking a watch from its waistcoat.',
      'Burning with curiosity, she ran across the field after it, and fortunately was just in time to see it pop down a hole.',
      'In another moment down went Alice after it, never once considering how she was to get out again.',
      'The rabbit-hole went straight on like a tunnel for some way, and then dipped suddenly down.',
      'Down, down, down. Would the fall never come to an end?',
      'I must be getting somewhere near the center of the earth, she said aloud.',
      'Presently she began again: I wonder if I shall fall right through the earth!',
      'How funny it will seem to come out among the people that walk with their heads downward!',
      'Down, down, down. There was nothing else to do, so Alice soon began talking again.',
      'Dinah will miss me very much tonight, I should think!',
    ],
  },
  aurelius: {
    id: 'aurelius',
    title: 'Meditations',
    author: 'Marcus Aurelius',
    lines: [
      'When you arise in the morning think of what a precious privilege it is to be alive.',
      'You have power over your mind, not outside events. Realize this, and you will find great strength.',
      'The happiness of your life depends upon the quality of your thoughts.',
      'Waste no more time arguing about what a good man should be. Be one.',
      'The soul becomes dyed with the color of its thoughts.',
      'Accept the things to which fate binds you, and love the people with whom fate brings you together.',
      'Never let the future disturb you; you will meet it with the same weapons of reason.',
      'Dwell on the beauty of life. Watch the stars, and see yourself running with them.',
      'Very little is needed to make a happy life; it is all within yourself in your way of thinking.',
      'The best revenge is to be unlike him who performed the injury.',
      'Look well into yourself; there is a source of strength which will always spring up if you will always look.',
      'Pass through this brief patch of time in harmony with nature, and come to your journey end with content.',
      'Everything we hear is an opinion, not a fact. Everything we see is a perspective, not the truth.',
      'If it is not right do not do it; if it is not true do not say it.',
      'Confine yourself to the present.',
      'The memory of everything is very soon overwhelmed in time.',
    ],
  },
  frankenstein: {
    id: 'frankenstein',
    title: 'Frankenstein',
    author: 'Mary Shelley',
    lines: [
      'You will rejoice to hear that no disaster has accompanied the commencement of an enterprise.',
      'I am already far north of London, and as I walk in the streets, I feel a cold northern breeze.',
      'This breeze, which has traveled from the regions towards which I am advancing, gives me a foretaste of those icy climes.',
      'Six years have passed since I resolved on my present undertaking.',
      'I can even now remember the hour from which I dedicated myself to this great enterprise.',
      'I commenced by inuring my body to hardship; I accompanied the whale-fishers on several expeditions.',
      'I voluntarily endured cold, famine, thirst, and want of sleep.',
      'My thoughts were once filled with sublime and transcendent visions of intellectual discovery.',
      'Life and death appeared to me ideal bounds, which I should first break through, and pour a torrent of light.',
      'No one can conceive the variety of feelings which bore me onwards, like a whirlwind.',
      'A new species would bless me as its creator and source; many happy natures would owe their being to me.',
      'Learn from me, if not by my precepts, at least by my example, how dangerous is the acquirement of knowledge.',
      'No one can imagine the variety of feelings which bore me onwards, like a whirlwind, among the first days of discovery.',
      'I collected bones from charnel-houses and disturbed, with profane fingers, the tremendous secrets of the human frame.',
      'It was on a dreary night of November that I beheld the accomplishment of my toils.',
    ],
  },
  pride_prejudice: {
    id: 'pride_prejudice',
    title: 'Pride and Prejudice',
    author: 'Jane Austen',
    lines: [
      'It is a truth universally acknowledged, that a single man in possession of a good fortune, must be in want of a wife.',
      'However little known the feelings of such a man may be, this truth is well fixed in the minds of the surrounding families.',
      'My dear Mr. Bennet, said his lady to him one day, have you heard that Netherfield Park is let at last?',
      'Mr. Bennet replied that he had not.',
      'But it is, returned she; for Mrs. Long has just been here, and she told me all about it.',
      'Mr. Bennet made no answer, waiting for the disclosure with patient amusement.',
      'Do you not want to know who has taken it? cried his wife impatiently.',
      'You want to tell me, and I have no objection to hearing it.',
      'Why, my dear, you must know, Mrs. Long says that Netherfield is taken by a young man of large fortune from the north.',
      'What a fine thing for our girls! What an established opportunity!',
      'How so? How can it affect them? You must visit him as soon as he arrives.',
      'I see no occasion for that. You and the girls may go, or you may send them by themselves.',
      'Mr. Bennet was so odd a mixture of quick parts, sarcastic humor, reserve, and caprice, that the experience of three-and-twenty years had been insufficient to make his wife understand his character.',
    ],
  },
  dracula: {
    id: 'dracula',
    title: 'Dracula',
    author: 'Bram Stoker',
    lines: [
      'The train arrived at Klausenburgh on the evening of the third of May.',
      'I made my way through the streets and found the hotel which had been described to me.',
      'The inhabitants of the district are very picturesque and wear strange, colorful cloaks.',
      'Welcome to my house! Enter freely and of your own free will!',
      'He made no motion of stepping to meet me, but stood like a statue, as though his gesture of welcome had fixed him into stone.',
      'The moment I had come within the door, he stepped forward and taking my hand held it with a grip of steel.',
      'His hand was as cold as ice, more like the hand of a dead than a living man.',
      'I am Dracula; and I bid you welcome, Mr. Harker, to my home.',
      'Come in; the night air is chill, and you must need to eat and rest.',
      'The light fell on a hard-looking mouth, with very red lips and sharp-looking teeth.',
      'As he spoke, he put his hands on my shoulders, and I shuddered at his touch.',
    ],
  },
  verne: {
    id: 'verne',
    title: 'Twenty Thousand Leagues Under the Sea',
    author: 'Jules Verne',
    lines: [
      'The year 1866 was signalized by a remarkable incident, a mysterious and puzzling phenomenon.',
      'For some time past vessels had been met by an enormous object, a long thing, spindle-shaped, occasionally phosphorescent.',
      'The monster was several hundred feet long and possessed incredible speed and agility.',
      'The sea was illuminated by an electric radiance that cast a strange glow across the waves.',
      'Captain Nemo looked at me with cold, penetrating eyes that seemed to read my very soul.',
      'You love the sea, Professor? Yes; I love it! The sea is everything.',
      'It covers seven tenths of the terrestrial globe. Its breath is pure and healthy.',
      'It is an immense reserve of nature, where life stirs and unfolds in majestic mystery.',
      'Here reigns supreme tranquility. The sea does not belong to despots.',
      'Upon its surface they can still exercise iniquitous rights, fight, tear each other to pieces.',
      'Ah, sir, live in the bosom of the waters! There alone is independence!',
    ],
  },
};

export const sampleContiguousPassage = (
  preferredBook?: CorpusBook,
  lineCount: number = 6
): SampledPassage => {
  const books: CorpusBook[] = ['sherlock', 'alice', 'aurelius', 'frankenstein', 'pride_prejudice', 'dracula', 'verne'];
  const bookKey = preferredBook || books[Math.floor(Math.random() * books.length)];
  const source = CORPUS[bookKey] || CORPUS.sherlock;

  const total = source.lines.length;
  const count = Math.min(lineCount, total);
  const maxStart = total - count;
  const startIndex = Math.floor(Math.random() * (maxStart + 1));

  const sampledLines = source.lines.slice(startIndex, startIndex + count);
  const rawText = sampledLines.join(' ');

  return {
    id: `${source.id}_${startIndex}`,
    sourceTitle: source.title,
    author: source.author,
    rawText,
    lineCount: count,
  };
};

export const formatPassageTokens = (
  rawText: string,
  includePunctuation: boolean,
  strictCaps: boolean
): string[] => {
  let cleaned = rawText.replace(/[—–]/g, ' ');

  if (!includePunctuation) {
    cleaned = cleaned.replace(/[^a-zA-Z0-9\\s]/g, '');
  }

  if (!strictCaps) {
    cleaned = cleaned.toLowerCase();
  }

  return cleaned.split(/\\s+/).filter((w) => w.length > 0);
};
""",

    # -------------------------------------------------------------------------
    # AUDIO & HAPTICS
    # -------------------------------------------------------------------------
    "src/engine/audio.ts": """class PlayfulAudioEngine {
  private ctx: any = null;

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

  playKeypress(streak: number = 0) {
    try {
      const ctx = this.getContext();
      if (!ctx) return;

      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      const filter = ctx.createBiquadFilter();

      filter.type = 'lowpass';
      filter.frequency.setValueAtTime(800 + Math.random() * 200, ctx.currentTime);

      const baseFreq = 340 + (streak % 8) * 14;
      osc.type = 'sine';
      osc.frequency.setValueAtTime(baseFreq, ctx.currentTime);
      osc.frequency.exponentialRampToValueAtTime(75, ctx.currentTime + 0.022);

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
    try {
      const ctx = this.getContext();
      if (!ctx) return;

      const notes = [
        { f: 523.25, d: 0.12, t: 0.00 },
        { f: 659.25, d: 0.12, t: 0.10 },
        { f: 783.99, d: 0.14, t: 0.20 },
        { f: 1046.50, d: 0.38, t: 0.32 },
      ];

      notes.forEach((n) => {
        const osc = ctx.createOscillator();
        const gain = ctx.createGain();
        osc.type = 'triangle';
        osc.frequency.setValueAtTime(n.f, ctx.currentTime + n.t);

        gain.gain.setValueAtTime(0.20, ctx.currentTime + n.t);
        gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + n.t + n.d);

        osc.connect(gain);
        gain.connect(ctx.destination);

        osc.start(ctx.currentTime + n.t);
        osc.stop(ctx.currentTime + n.t + n.d + 0.02);
      });
    } catch {}
  }

  playMiniTurbo() {
    try {
      const ctx = this.getContext();
      if (!ctx) return;

      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = 'sine';
      osc.frequency.setValueAtTime(987.77, ctx.currentTime);
      osc.frequency.setValueAtTime(1318.51, ctx.currentTime + 0.06);

      gain.gain.setValueAtTime(0.16, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.30);

      osc.connect(gain);
      gain.connect(ctx.destination);

      osc.start();
      osc.stop(ctx.currentTime + 0.32);
    } catch {}
  }

  playWordSnap() {
    try {
      const ctx = this.getContext();
      if (!ctx) return;

      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = 'triangle';
      osc.frequency.setValueAtTime(540, ctx.currentTime);
      osc.frequency.exponentialRampToValueAtTime(260, ctx.currentTime + 0.04);
      gain.gain.setValueAtTime(0.08, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.04);

      osc.connect(gain);
      gain.connect(ctx.destination);

      osc.start();
      osc.stop(ctx.currentTime + 0.045);
    } catch {}
  }

  playSoftError() {
    try {
      const ctx = this.getContext();
      if (!ctx) return;

      const osc = ctx.createOscillator();
      const gain = ctx.createGain();
      osc.type = 'sine';
      osc.frequency.setValueAtTime(130, ctx.currentTime);
      osc.frequency.exponentialRampToValueAtTime(50, ctx.currentTime + 0.08);
      gain.gain.setValueAtTime(0.12, ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.08);

      osc.connect(gain);
      gain.connect(ctx.destination);

      osc.start();
      osc.stop(ctx.currentTime + 0.09);
    } catch {}
  }
}

export const playfulAudio = new PlayfulAudioEngine();
""",

    "src/engine/haptics.ts": """import * as Haptics from 'expo-haptics';
import { Platform } from 'react-native';

export const triggerSubtleHaptic = async () => {
  if (Platform.OS === 'web') return;
  try {
    await Haptics.impactAsync(Haptics.ImpactFeedbackStyle.Light);
  } catch {}
};

export const triggerVictoryHaptic = async () => {
  if (Platform.OS === 'web') return;
  try {
    await Haptics.notificationAsync(Haptics.NotificationFeedbackType.Success);
  } catch {}
};

export const triggerErrorHaptic = async () => {
  if (Platform.OS === 'web') return;
  try {
    await Haptics.notificationAsync(Haptics.NotificationFeedbackType.Warning);
  } catch {}
};
""",

    # -------------------------------------------------------------------------
    # TYPING METRICS
    # -------------------------------------------------------------------------
    "src/engine/typing.ts": """import { FlowRating } from '../types/game';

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
""",

    # -------------------------------------------------------------------------
    # STORES
    # -------------------------------------------------------------------------
    "src/store/profile-store.ts": """import { create } from 'zustand';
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
""",

    "src/store/game-store.ts": """import { create } from 'zustand';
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
""",

    # -------------------------------------------------------------------------
    # WELCOME / ONBOARDING MODAL COMPONENT
    # -------------------------------------------------------------------------
    "src/components/welcome-modal.tsx": """import React from 'react';
import { View, Text } from 'react-native';
import Animated, { useSharedValue, useAnimatedStyle, withSpring } from 'react-native-reanimated';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';
import { Button } from './button';

interface WelcomeModalProps {
  visible: boolean;
  onDismiss: () => void;
  theme: AppTheme;
}

export const WelcomeModal: React.FC<WelcomeModalProps> = ({ visible, onDismiss, theme }) => {
  const styles = createAppStyles(theme);
  const scale = useSharedValue(0.88);

  React.useEffect(() => {
    if (visible) {
      scale.value = withSpring(1, { damping: 14 });
    }
  }, [visible]);

  const animStyle = useAnimatedStyle(() => ({
    transform: [{ scale: scale.value }],
  }));

  if (!visible) return null;

  return (
    <View style={styles.modalBackdrop}>
      <Animated.View style={[styles.modalCard, animStyle]}>
        <Text style={{ fontSize: 50, marginBottom: 4 }}>🎈</Text>
        <Text style={styles.headerTitle}>Welcome to Thumby!</Text>
        <Text style={[styles.headerSubtitle, { textAlign: 'center', marginVertical: 8 }]}>
          The joyful papercraft dual-thumb typing adventure.
        </Text>

        <View style={{ width: '100%', gap: 10, marginVertical: 14 }}>
          <View style={[styles.toggleBadge, { flexDirection: 'row', alignItems: 'center', gap: 10, paddingVertical: 10 }]}>
            <Text style={{ fontSize: 24 }}>📜</Text>
            <View style={{ flex: 1 }}>
              <Text style={[styles.toggleBadgeText, { color: theme.colors.textPrimary, fontWeight: '900' }]}>
                Real Literature Sprints
              </Text>
              <Text style={[styles.headerSubtitle, { fontSize: 11 }]}>
                Type random 6-line contiguous passages from timeless classics.
              </Text>
            </View>
          </View>

          <View style={[styles.toggleBadge, { flexDirection: 'row', alignItems: 'center', gap: 10, paddingVertical: 10 }]}>
            <Text style={{ fontSize: 24 }}>🏎️</Text>
            <View style={{ flex: 1 }}>
              <Text style={[styles.toggleBadgeText, { color: theme.colors.textPrimary, fontWeight: '900' }]}>
                Mario Kart Drift Combos
              </Text>
              <Text style={[styles.headerSubtitle, { fontSize: 11 }]}>
                Hold streaks to unlock Mini-Turbos, Flame Boosts, and Star Power!
              </Text>
            </View>
          </View>

          <View style={[styles.toggleBadge, { flexDirection: 'row', alignItems: 'center', gap: 10, paddingVertical: 10 }]}>
            <Text style={{ fontSize: 24 }}>📊</Text>
            <View style={{ flex: 1 }}>
              <Text style={[styles.toggleBadgeText, { color: theme.colors.textPrimary, fontWeight: '900' }]}>
                Global Typist Benchmarks
              </Text>
              <Text style={[styles.headerSubtitle, { fontSize: 11 }]}>
                Track where your WPM velocity ranks in the real world.
              </Text>
            </View>
          </View>
        </View>

        <Button
          label="LET'S GET TYPING! 🚀"
          variant="primary"
          onPress={onDismiss}
          theme={theme}
          style={{ width: '100%', minHeight: 56, marginTop: 4 }}
        />
      </Animated.View>
    </View>
  );
};
""",

    # -------------------------------------------------------------------------
    # WPM BENCHMARK LADDER CARD
    # -------------------------------------------------------------------------
    "src/components/benchmark-card.tsx": """import React from 'react';
import { View, Text } from 'react-native';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';

interface BenchmarkCardProps {
  bestWpm: number;
  theme: AppTheme;
}

const TIERS = [
  { min: 0, max: 35, emoji: '🐢', name: 'Casual Texter', desc: 'Standard smartphone speed' },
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
            What does your speed mean?
          </Text>
        </View>

        <View
          style={[
            styles.toggleBadge,
            {
              borderColor: theme.colors.actionYellow,
              backgroundColor: theme.isDark ? '#2A2518' : '#FFF9E6',
              paddingVertical: 4,
              paddingHorizontal: 10,
            },
          ]}
        >
          <Text style={[styles.toggleBadgeText, { color: theme.colors.actionYellow, fontWeight: '900', fontSize: 11 }]}>
            {currentTier.emoji} {currentTier.name.toUpperCase()}
          </Text>
        </View>
      </View>

      <View style={{ marginTop: 10, gap: 6 }}>
        {TIERS.map((tier) => {
          const isActive = bestWpm >= tier.min && bestWpm <= tier.max;
          return (
            <View
              key={tier.name}
              style={[
                styles.rowBetween,
                {
                  paddingVertical: 5,
                  paddingHorizontal: 8,
                  borderRadius: 8,
                  backgroundColor: isActive
                    ? theme.isDark ? '#242F4A' : '#EFECE0'
                    : 'transparent',
                },
              ]}
            >
              <View style={{ flexDirection: 'row', alignItems: 'center', gap: 6 }}>
                <Text style={{ fontSize: 14 }}>{tier.emoji}</Text>
                <Text
                  style={{
                    fontSize: 12,
                    fontWeight: isActive ? '900' : '700',
                    color: isActive ? theme.colors.textPrimary : theme.colors.textSecondary,
                  }}
                >
                  {tier.name} ({tier.min === 0 ? '<35' : tier.max === 999 ? '96+' : `${tier.min}-${tier.max}`} WPM)
                </Text>
              </View>

              <Text style={{ fontSize: 11, fontWeight: '600', color: theme.colors.textMuted }}>
                {tier.desc}
              </Text>
            </View>
          );
        })}
      </View>
    </View>
  );
};
""",

    # -------------------------------------------------------------------------
    # COMPACT SPEED GRAPH
    # -------------------------------------------------------------------------
    "src/components/speed-graph.tsx": """import React from 'react';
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
        <Text style={[styles.headerSubtitle, { textAlign: 'center', marginVertical: 8 }]}>
          🚀 Complete your first 6-line challenge to unlock your speed graph!
        </Text>
      </View>
    );
  }

  const displayRuns = [...history].slice(0, 10).reverse();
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

      <View style={{ height: 85, flexDirection: 'row', alignItems: 'flex-end', gap: 6, marginTop: 10 }}>
        {displayRuns.map((run, idx) => {
          const barHeight = Math.max(14, (run.wpm / maxWpm) * 65);
          const isTopScore = run.wpm === maxWpm;

          return (
            <View key={`graph-run-${idx}`} style={{ flex: 1, alignItems: 'center', height: '100%', justifyContent: 'flex-end' }}>
              <Text style={{ fontSize: 9, fontWeight: '800', color: theme.colors.textSecondary, marginBottom: 2 }}>
                {run.wpm}
              </Text>
              <View
                style={{
                  width: '85%',
                  height: barHeight,
                  backgroundColor: isTopScore ? theme.colors.actionYellow : theme.colors.primaryBtn,
                  borderRadius: 5,
                  borderBottomWidth: 2.5,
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
""",

    # -------------------------------------------------------------------------
    # RESULTS MODAL & CONFETTI
    # -------------------------------------------------------------------------
    "src/components/confetti.tsx": """import React, { useEffect } from 'react';
import { View, Text, StyleSheet, Dimensions } from 'react-native';
import Animated, { useSharedValue, useAnimatedStyle, withTiming, withDelay, Easing } from 'react-native-reanimated';

const CONFETTI_COLORS = ['#58CC02', '#FFC800', '#FF4B72', '#1CB0F6', '#CE82FF', '#FF9600'];
const { width: SCREEN_WIDTH } = Dimensions.get('window');

interface ConfettiPieceProps {
  index: number;
}

const ConfettiPiece: React.FC<ConfettiPieceProps> = ({ index }) => {
  const startX = Math.random() * SCREEN_WIDTH;
  const targetX = startX + (Math.random() * 140 - 70);
  const color = CONFETTI_COLORS[index % CONFETTI_COLORS.length];
  const size = 10 + Math.random() * 10;
  const isStar = index % 3 === 0;

  const posY = useSharedValue(-40);
  const posX = useSharedValue(startX);
  const rot = useSharedValue(0);
  const opac = useSharedValue(1);

  useEffect(() => {
    const delay = Math.random() * 300;
    posY.value = withDelay(
      delay,
      withTiming(750, { duration: 2000 + Math.random() * 600, easing: Easing.out(Easing.quad) })
    );
    posX.value = withDelay(delay, withTiming(targetX, { duration: 2200 }));
    rot.value = withDelay(delay, withTiming(1080, { duration: 2200 }));
    opac.value = withDelay(1600, withTiming(0, { duration: 600 }));
  }, []);

  const animStyle = useAnimatedStyle(() => ({
    transform: [
      { translateX: posX.value },
      { translateY: posY.value },
      { rotate: `${rot.value}deg` },
    ],
    opacity: opac.value,
  }));

  if (isStar) {
    return (
      <Animated.View style={[{ position: 'absolute', top: 0, left: 0 }, animStyle]}>
        <Text style={{ fontSize: size, color }}>★</Text>
      </Animated.View>
    );
  }

  return (
    <Animated.View
      style={[
        {
          position: 'absolute',
          top: 0,
          left: 0,
          width: size,
          height: size * 1.5,
          backgroundColor: color,
          borderRadius: 3,
        },
        animStyle,
      ]}
    />
  );
};

export const ConfettiCannon: React.FC = () => {
  const pieces = Array.from({ length: 50 });
  return (
    <View pointerEvents="none" style={StyleSheet.absoluteFill}>
      {pieces.map((_, i) => (
        <ConfettiPiece key={`confetti-${i}`} index={i} />
      ))}
    </View>
  );
};
""",

    "src/components/results-modal.tsx": """import React from 'react';
import { View, Text } from 'react-native';
import Animated, { useSharedValue, useAnimatedStyle, withSpring } from 'react-native-reanimated';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';
import { Button } from './button';
import { StatBadge } from './stat-badge';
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
        <Text style={{ fontSize: 46, marginBottom: 4 }}>{stars}</Text>

        <View
          style={[
            styles.toggleBadge,
            {
              borderColor: theme.colors.actionYellow,
              backgroundColor: theme.isDark ? '#2A2518' : '#FFF9E6',
              marginBottom: 10,
            },
          ]}
        >
          <Text style={[styles.toggleBadgeText, { color: theme.colors.actionYellow, fontWeight: '900' }]}>
            +{summary.xpEarned} XP EARNED! 💎
          </Text>
        </View>

        <Text style={styles.headerTitle}>CHALLENGE COMPLETE!</Text>
        <Text style={[styles.headerSubtitle, { textAlign: 'center', marginBottom: 16 }]}>
          {summary.bookTitle} • 6 Lines Finished
        </Text>

        <View style={styles.statGrid}>
          <StatBadge label="Speed" value={`${summary.wpm} WPM`} theme={theme} highlight />
          <StatBadge label="Accuracy" value={`${summary.accuracy}%`} theme={theme} />
          <StatBadge label="Max Streak" value={`${summary.maxStreak}x`} theme={theme} />
        </View>

        <View style={styles.statGrid}>
          <StatBadge label="Raw CPM" value={`${summary.rawCpm}`} theme={theme} />
          <StatBadge label="Burst" value={`${summary.peakBurstWpm}`} theme={theme} />
          <StatBadge label="Time" value={`${summary.duration}s`} theme={theme} />
        </View>

        <View style={{ width: '100%', gap: 10, marginTop: 18 }}>
          <Button
            label="⚡ NEXT 6-LINE SPRINT"
            variant="primary"
            onPress={onNext}
            theme={theme}
            style={{ minHeight: 58 }}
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
""",

    "src/components/button.tsx": """import React from 'react';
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
    translateY.value = withSpring(4, { damping: 15 });
  };

  const handlePressOut = () => {
    translateY.value = withSpring(0, { damping: 15 });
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
    textColor = '#000000';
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
""",

    "src/components/teleprompter.tsx": """import React from 'react';
import { View, Text } from 'react-native';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';
import { TurboTier } from '../types/game';

interface TeleprompterProps {
  words: string[];
  activeWordIndex: number;
  inputBuffer: string;
  turboTier: TurboTier;
  theme: AppTheme;
}

export const Teleprompter: React.FC<TeleprompterProps> = ({
  words,
  activeWordIndex,
  inputBuffer,
  turboTier,
  theme,
}) => {
  const styles = createAppStyles(theme);

  const activeDeck = words.slice(activeWordIndex, activeWordIndex + 5);
  const previewDeck = words.slice(activeWordIndex + 5, activeWordIndex + 12);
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
    <View style={[styles.teleprompterContainer, { borderColor: getBorderColor() }]}>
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
                {isCaretHere && <View style={styles.caret} />}
                <Text style={charStyle}>{char}</Text>
              </React.Fragment>
            );
          })}
          {inputBuffer.length >= activeWord.length && <View style={styles.caret} />}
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
            style={[styles.charFont, styles.charMuted, { fontSize: 20 }]}
          >
            {w}
          </Text>
        ))}
      </View>
    </View>
  );
};
""",

    "src/components/turbo-meter.tsx": """import React from 'react';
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
        return { label: '⭐ STAR POWER FLOW (5.0x)', color: theme.colors.turboStar, progress: 1.0 };
      case 'ultra':
        return { label: '🍄 ULTRA-TURBO BOOST (3.0x)', color: theme.colors.turboUltra, progress: Math.min(streak / 40, 1) };
      case 'super':
        return { label: '🔥 SUPER-TURBO BOOST (2.0x)', color: theme.colors.turboSuper, progress: Math.min(streak / 25, 1) };
      case 'mini':
        return { label: '⚡ MINI-TURBO DRIFT (1.5x)', color: theme.colors.turboMini, progress: Math.min(streak / 15, 1) };
      default:
        return { label: '🏎️ COMBO CHARGER', color: theme.colors.textSecondary, progress: Math.min(streak / 8, 1) };
    }
  };

  const { label, color, progress } = getTierInfo();

  return (
    <View style={styles.turboMeterContainer}>
      <View style={styles.rowBetween}>
        <Text style={[styles.statLabel, { fontSize: 11, color }]}>{label}</Text>
        <Text style={[styles.statValue, { fontSize: 13, color }]}>{streak} STREAK</Text>
      </View>
      <View style={styles.turboTrack}>
        <View style={[styles.turboFill, { width: `${progress * 100}%`, backgroundColor: color }]} />
      </View>
    </View>
  );
};
""",

    "src/components/stat-badge.tsx": """import React from 'react';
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
""",

    # -------------------------------------------------------------------------
    # SCREENS
    # -------------------------------------------------------------------------
    "app/_layout.tsx": """import React from 'react';
import { Stack } from 'expo-router';
import { StatusBar } from 'expo-status-bar';
import { SafeAreaProvider } from 'react-native-safe-area-context';
import { useProfileStore } from '../src/store/profile-store';
import { darkTheme, lightTheme } from '../src/styles/theme';

export default function RootLayout() {
  const themeMode = useProfileStore((s) => s.themeMode);
  const theme = themeMode === 'dark' ? darkTheme : lightTheme;

  return (
    <SafeAreaProvider>
      <StatusBar style={theme.isDark ? 'light' : 'dark'} />
      <Stack
        screenOptions={{
          headerShown: false,
          contentStyle: { backgroundColor: theme.colors.background },
          animation: 'fade',
        }}
      >
        <Stack.Screen name="index" />
        <Stack.Screen name="game" options={{ gestureEnabled: false, animation: 'none' }} />
        <Stack.Screen name="settings" options={{ presentation: 'modal' }} />
      </Stack>
    </SafeAreaProvider>
  );
}
""",

    "app/index.tsx": """import React from 'react';
import { View, Text, ScrollView, Pressable } from 'react-native';
import { useRouter } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { useProfileStore } from '../src/store/profile-store';
import { useGameStore } from '../src/store/game-store';
import { darkTheme, lightTheme } from '../src/styles/theme';
import { createAppStyles } from '../src/styles/styles';
import { Button } from '../src/components/button';
import { StatBadge } from '../src/components/stat-badge';
import { SpeedGraph } from '../src/components/speed-graph';
import { BenchmarkCard } from '../src/components/benchmark-card';
import { WelcomeModal } from '../src/components/welcome-modal';
import { CorpusBook } from '../src/types/game';

const BOOKS: { id: CorpusBook; title: string; author: string }[] = [
  { id: 'sherlock', title: '🕵️ Sherlock Holmes', author: 'Conan Doyle' },
  { id: 'alice', title: '🐇 Alice in Wonderland', author: 'Lewis Carroll' },
  { id: 'aurelius', title: '🏛️ Meditations', author: 'Marcus Aurelius' },
  { id: 'frankenstein', title: '⚡ Frankenstein', author: 'Mary Shelley' },
  { id: 'pride_prejudice', title: '📖 Pride & Prejudice', author: 'Jane Austen' },
  { id: 'dracula', title: '🧛 Dracula', author: 'Bram Stoker' },
  { id: 'verne', title: '🌊 20,000 Leagues Under Sea', author: 'Jules Verne' },
];

export default function HomeScreen() {
  const router = useRouter();
  const insets = useSafeAreaInsets();
  const {
    themeMode,
    selectedBook,
    setBook,
    totalXp,
    bestWpm,
    averageAccuracy,
    includePunctuation,
    strictCaps,
    showWelcome,
    history,
    togglePunctuation,
    toggleStrictCaps,
    dismissWelcome,
    openWelcome,
  } = useProfileStore();

  const theme = themeMode === 'dark' ? darkTheme : lightTheme;
  const styles = createAppStyles(theme);
  const startNewChallenge = useGameStore((s) => s.startNewChallenge);

  const handleLaunchChallenge = (bookKey?: CorpusBook) => {
    if (bookKey) setBook(bookKey);
    startNewChallenge();
    router.push('/game');
  };

  return (
    <View style={styles.screenWrapper}>
      {/* Animated Welcome / Tour Modal */}
      <WelcomeModal
        visible={showWelcome}
        onDismiss={dismissWelcome}
        theme={theme}
      />

      <View style={[styles.screenContainer, { paddingTop: insets.top + 14, paddingBottom: insets.bottom + 12 }]}>
        <ScrollView showsVerticalScrollIndicator={false} contentContainerStyle={{ paddingVertical: 4 }}>
          {/* Top Bar */}
          <View style={styles.rowBetween}>
            <View>
              <Text style={styles.headerTitle}>Thumby 🎈</Text>
              <Text style={styles.headerSubtitle}>Papercraft Dual-Thumb Typing Arena</Text>
            </View>
            <View style={{ flexDirection: 'row', gap: 6, alignItems: 'center' }}>
              <Pressable
                style={[styles.toggleBadge, { borderColor: theme.colors.actionYellow, backgroundColor: theme.colors.surface, paddingHorizontal: 10 }]}
                onPress={openWelcome}
              >
                <Text style={[styles.toggleBadgeText, { color: theme.colors.actionYellow, fontWeight: '900', fontSize: 11 }]}>
                  Tour 💡
                </Text>
              </Pressable>
              <View style={[styles.toggleBadge, { borderColor: theme.colors.primaryBtn, backgroundColor: theme.colors.surface, paddingHorizontal: 10 }]}>
                <Text style={[styles.toggleBadgeText, { color: theme.colors.primaryBtn, fontWeight: '900', fontSize: 11 }]}>
                  💎 {totalXp} XP
                </Text>
              </View>
              <Button
                label="⚙"
                variant="secondary"
                onPress={() => router.push('/settings')}
                theme={theme}
                style={{ minHeight: 38, width: 40, paddingHorizontal: 0 }}
              />
            </View>
          </View>

          {/* Core Velocity HUD */}
          <View style={[styles.statGrid, { marginVertical: 10 }]}>
            <StatBadge label="Top Velocity" value={`${bestWpm} WPM`} theme={theme} highlight />
            <StatBadge label="Accuracy" value={`${averageAccuracy}%`} theme={theme} />
            <StatBadge label="Sprints" value={`${history.length}`} theme={theme} />
          </View>

          {/* Quick Syntax Toggles */}
          <View style={styles.toggleControlBar}>
            <Pressable
              style={[styles.toggleBadge, includePunctuation ? styles.toggleBadgeActive : null]}
              onPress={togglePunctuation}
            >
              <Text style={[styles.toggleBadgeText, includePunctuation ? styles.toggleBadgeTextActive : null]}>
                {includePunctuation ? '🔤 Punctuation: FULL' : '⚡ Punctuation: OFF'}
              </Text>
            </Pressable>

            <Pressable
              style={[styles.toggleBadge, strictCaps ? styles.toggleBadgeActive : null]}
              onPress={toggleStrictCaps}
            >
              <Text style={[styles.toggleBadgeText, strictCaps ? styles.toggleBadgeTextActive : null]}>
                {strictCaps ? '🔡 Case: STRICT' : '🔡 Case: LOWER'}
              </Text>
            </Pressable>
          </View>

          {/* PRIMARY HERO CALL TO ACTION */}
          <View style={{ marginVertical: 10 }}>
            <Button
              label="🎲 INSTANT 6-LINE SPRINT"
              variant="yellow"
              onPress={() => handleLaunchChallenge()}
              theme={theme}
              style={{ minHeight: 62 }}
            />
          </View>

          {/* LITERATURE UNIVERSES */}
          <Text style={[styles.statLabel, { marginVertical: 6, textAlign: 'center' }]}>
            SELECT A BOOK UNIVERSE
          </Text>

          <View style={{ gap: 7 }}>
            {BOOKS.map((b) => (
              <Button
                key={b.id}
                label={b.title}
                subtitle={`Contiguous 6-line prose by ${b.author}`}
                variant={selectedBook === b.id ? 'primary' : 'secondary'}
                onPress={() => handleLaunchChallenge(b.id)}
                theme={theme}
              />
            ))}
          </View>

          {/* BOTTOM SECTION: BENCHMARKS & COMPACT SPEED GRAPH */}
          <View style={{ marginTop: 18 }}>
            <BenchmarkCard bestWpm={bestWpm} theme={theme} />
            <SpeedGraph history={history} theme={theme} />
          </View>
        </ScrollView>
      </View>
    </View>
  );
}
""",

    "app/game.tsx": """import React, { useEffect, useRef, useState } from 'react';
import { View, TextInput, Text, Pressable, Platform } from 'react-native';
import Animated, { useSharedValue, useAnimatedStyle, withSequence, withTiming, withRepeat } from 'react-native-reanimated';
import { useRouter } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { useProfileStore } from '../src/store/profile-store';
import { useGameStore } from '../src/store/game-store';
import { darkTheme, lightTheme } from '../src/styles/theme';
import { createAppStyles } from '../src/styles/styles';
import { Teleprompter } from '../src/components/teleprompter';
import { StatBadge } from '../src/components/stat-badge';
import { TurboMeter } from '../src/components/turbo-meter';
import { Button } from '../src/components/button';
import { ConfettiCannon } from '../src/components/confetti';
import { ResultsModal } from '../src/components/results-modal';

export default function GameScreen() {
  const router = useRouter();
  const insets = useSafeAreaInsets();
  const inputRef = useRef<TextInput>(null);
  const [isFocused, setIsFocused] = useState(true);

  const { themeMode } = useProfileStore();
  const theme = themeMode === 'dark' ? darkTheme : lightTheme;
  const styles = createAppStyles(theme);

  const {
    status,
    currentPassage,
    words,
    wordIndex,
    inputBuffer,
    wpm,
    rawCpm,
    accuracy,
    streak,
    turboTier,
    activePowerupText,
    timeElapsed,
    mistakes,
    lastSummary,
    handleInput,
    tickTimer,
    startNewChallenge,
    resetGame,
  } = useGameStore();

  const shakeX = useSharedValue(0);
  const floatY = useSharedValue(0);
  const prevMistakesRef = useRef(mistakes);

  useEffect(() => {
    if (mistakes > prevMistakesRef.current) {
      shakeX.value = withSequence(
        withTiming(-9, { duration: 35 }),
        withTiming(9, { duration: 35 }),
        withTiming(-5, { duration: 35 }),
        withTiming(5, { duration: 35 }),
        withTiming(0, { duration: 35 })
      );
    }
    prevMistakesRef.current = mistakes;
  }, [mistakes]);

  useEffect(() => {
    if (streak >= 10) {
      floatY.value = withRepeat(
        withSequence(
          withTiming(-4, { duration: 300 }),
          withTiming(4, { duration: 300 })
        ),
        -1,
        true
      );
    } else {
      floatY.value = withTiming(0, { duration: 150 });
    }
  }, [streak]);

  const animatedDeckStyle = useAnimatedStyle(() => ({
    transform: [
      { translateX: shakeX.value },
      { translateY: floatY.value },
    ],
  }));

  const focusInput = () => {
    inputRef.current?.focus();
    setIsFocused(true);
  };

  useEffect(() => {
    const timer = setTimeout(focusInput, 60);
    return () => clearTimeout(timer);
  }, []);

  useEffect(() => {
    if (Platform.OS === 'web' && typeof window !== 'undefined') {
      const handleKeyDown = (e: KeyboardEvent) => {
        if (e.key === 'Backspace' && document.activeElement !== inputRef.current) {
          e.preventDefault();
          inputRef.current?.focus();
        }
        if (e.code === 'Space' && e.target === document.body) {
          e.preventDefault();
        }
      };
      window.addEventListener('keydown', handleKeyDown);
      return () => window.removeEventListener('keydown', handleKeyDown);
    }
  }, []);

  useEffect(() => {
    if (status !== 'running') return;
    const interval = setInterval(tickTimer, 1000);
    return () => clearInterval(interval);
  }, [status]);

  return (
    <View style={styles.screenWrapper}>
      {status === 'finished' && lastSummary && (
        <>
          <ConfettiCannon />
          <ResultsModal
            summary={lastSummary}
            onNext={() => startNewChallenge()}
            onHome={() => {
              resetGame();
              router.replace('/');
            }}
            theme={theme}
          />
        </>
      )}

      <Pressable
        style={[styles.screenContainer, { paddingTop: insets.top + 8, paddingBottom: insets.bottom + 8 }]}
        onPress={focusInput}
      >
        {activePowerupText && (
          <View style={[styles.powerupToast, { backgroundColor: theme.colors.surfaceElevated, borderColor: theme.colors.actionYellow }]}>
            <Text style={styles.powerupToastText}>{activePowerupText}</Text>
          </View>
        )}

        <TextInput
          ref={inputRef}
          value={inputBuffer}
          onChangeText={handleInput}
          onFocus={() => setIsFocused(true)}
          onBlur={() => setIsFocused(false)}
          autoFocus
          autoCorrect={false}
          autoCapitalize="none"
          spellCheck={false}
          keyboardType="ascii-capable"
          style={{ position: 'absolute', opacity: 0.01, width: '100%', height: 40, bottom: 0 }}
        />

        <View style={styles.statGrid}>
          <StatBadge label="Speed" value={`${wpm} WPM`} theme={theme} highlight />
          <StatBadge label="Raw CPM" value={`${rawCpm}`} theme={theme} />
          <StatBadge label="Accuracy" value={`${accuracy}%`} theme={theme} />
          <StatBadge label="Progress" value={`${wordIndex + 1}/${words.length}`} theme={theme} />
          <StatBadge label="Elapsed" value={`${timeElapsed}s`} theme={theme} />
        </View>

        <TurboMeter streak={streak} tier={turboTier} theme={theme} />

        <View style={[styles.rowBetween, { marginVertical: 4 }]}>
          <Text style={[styles.statLabel, { color: theme.colors.actionYellow, fontSize: 11 }]}>
            {currentPassage?.sourceTitle.toUpperCase()} (6 RANDOM LINES)
          </Text>
          <Button
            label="🎲 REROLL"
            variant="secondary"
            onPress={() => startNewChallenge()}
            theme={theme}
            style={{ minHeight: 34, paddingHorizontal: 12 }}
          />
        </View>

        <Animated.View style={[{ flex: 1, justifyContent: 'center' }, animatedDeckStyle]}>
          {!isFocused && status !== 'finished' && (
            <Pressable style={styles.focusOverlay} onPress={focusInput}>
              <Text style={styles.focusText}>TAP SCREEN TO FOCUS KEYBOARD</Text>
            </Pressable>
          )}

          <Teleprompter
            words={words}
            activeWordIndex={wordIndex}
            inputBuffer={inputBuffer}
            turboTier={turboTier}
            theme={theme}
          />

          <Text style={[styles.headerSubtitle, { textAlign: 'center', marginTop: 10 }]}>
            Type all 6 lines • Completes automatically on the last word! 🎉
          </Text>
        </Animated.View>
      </Pressable>
    </View>
  );
}
""",

    "app/settings.tsx": """import React from 'react';
import { View, Text } from 'react-native';
import { useRouter } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { useProfileStore } from '../src/store/profile-store';
import { darkTheme, lightTheme } from '../src/styles/theme';
import { createAppStyles } from '../src/styles/styles';
import { Button } from '../src/components/button';

export default function SettingsScreen() {
  const router = useRouter();
  const insets = useSafeAreaInsets();
  const { themeMode, toggleTheme, includePunctuation, togglePunctuation, strictCaps, toggleStrictCaps, openWelcome } = useProfileStore();
  const theme = themeMode === 'dark' ? darkTheme : lightTheme;
  const styles = createAppStyles(theme);

  return (
    <View style={styles.screenWrapper}>
      <View style={[styles.screenContainer, { paddingTop: insets.top + 24, paddingBottom: insets.bottom + 12 }]}>
        <View style={styles.rowBetween}>
          <Text style={styles.headerTitle}>Studio Preferences</Text>
          <Button
            label="Close"
            variant="secondary"
            onPress={() => router.back()}
            theme={theme}
            style={{ minHeight: 38, paddingHorizontal: 16 }}
          />
        </View>

        <View style={{ marginVertical: theme.spacing.lg }}>
          <Text style={[styles.statLabel, { marginBottom: 8 }]}>INTERFACE THEME</Text>
          <Button
            label={`Current Theme: ${themeMode === 'dark' ? 'Blueberry Night (Dark)' : 'Vanilla Cardstock (Light)'}`}
            onPress={toggleTheme}
            theme={theme}
          />
        </View>

        <View style={{ marginVertical: theme.spacing.sm, gap: 10 }}>
          <Text style={[styles.statLabel, { marginBottom: 4 }]}>TYPING ENGINE PREFERENCES</Text>
          <Button
            label={`Punctuation Mode: ${includePunctuation ? 'FULL PUNCTUATION' : 'ALPHA ONLY (OFF)'}`}
            variant="secondary"
            onPress={togglePunctuation}
            theme={theme}
          />
          <Button
            label={`Case Sensitivity: ${strictCaps ? 'STRICT CAPS' : 'LOWERCASE ONLY'}`}
            variant="secondary"
            onPress={toggleStrictCaps}
            theme={theme}
          />
          <Button
            label="REPLAY WELCOME TOUR 🎈"
            variant="yellow"
            onPress={() => {
              openWelcome();
              router.back();
            }}
            theme={theme}
          />
        </View>
      </View>
    </View>
  );
}
"""
}

# -----------------------------------------------------------------------------
# 3. BUILD RUNNER
# -----------------------------------------------------------------------------
def main():
    target_dir = sys.argv[1] if len(sys.argv) > 1 else "."
    target_dir = os.path.abspath(target_dir)
    os.makedirs(target_dir, exist_ok=True)

    print(f"🎈 [THUMBY 7.0 - Papercraft Dual-Thumb Typing Adventure] Target: {target_dir}")

    for json_name, json_data in [
        ("package.json", PACKAGE_JSON),
        ("app.json", APP_JSON),
        ("tsconfig.json", TSCONFIG_JSON),
    ]:
        dest_path = os.path.join(target_dir, json_name)
        with open(dest_path, "w", encoding="utf-8") as f:
            json.dump(json_data, f, indent=2)
            f.write("\n")
        print(f"  ✓ Serialized: {json_name}")

    for rel_path, content in FILES.items():
        full_path = os.path.join(target_dir, rel_path)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content.strip() + "\n")
        print(f"  ✓ Updated: {rel_path}")

    print("\n🚀 Ready! Launch with:")
    print("   python3 build_hyperthumb.py .")
    print("   npx expo start -c")

if __name__ == "__main__":
    main()
