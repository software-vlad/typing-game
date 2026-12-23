import React from 'react';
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
