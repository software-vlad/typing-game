import React, { useEffect } from 'react';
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
