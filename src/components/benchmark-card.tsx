import React from 'react';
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
