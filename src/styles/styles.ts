import { StyleSheet, Platform } from 'react-native';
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
