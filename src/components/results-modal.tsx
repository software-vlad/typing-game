import React from 'react';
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
