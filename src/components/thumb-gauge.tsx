import React from 'react';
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
