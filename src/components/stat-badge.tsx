import React from 'react';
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
