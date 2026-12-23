export interface AppTheme {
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
