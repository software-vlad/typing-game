import React from 'react';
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
