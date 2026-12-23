import React, { useEffect } from 'react';
import { View, Text, ScrollView } from 'react-native';
import { useRouter } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { useProfileStore } from '../src/store/profile-store';
import { useGameStore } from '../src/store/game-store';
import { darkTheme, lightTheme } from '../src/styles/theme';
import { createAppStyles } from '../src/styles/styles';
import { Button } from '../src/components/button';
import { StatBadge } from '../src/components/stat-badge';
import { ConfettiCannon } from '../src/components/confetti';
import { RunSummary } from '../src/types/game';

export default function ResultsScreen() {
  const router = useRouter();
  const insets = useSafeAreaInsets();
  const themeMode = useProfileStore((s) => s.themeMode);
  const theme = themeMode === 'dark' ? darkTheme : lightTheme;
  const styles = createAppStyles(theme);

  const { wpm, rawCpm, peakBurstWpm, accuracy, maxStreak, peakTurbo, mistakes, currentPassage, timeElapsed } = useGameStore();
  const recordRun = useProfileStore((s) => s.recordRun);

  let rating = 'Standard';
  let stars = '⭐';
  if (wpm >= 75 && accuracy >= 97) { rating = 'Star Master'; stars = '⭐⭐⭐'; }
  else if (wpm >= 60 && accuracy >= 94) { rating = 'Triple Crown'; stars = '⭐⭐⭐'; }
  else if (wpm >= 45 && accuracy >= 90) { rating = 'Diamond'; stars = '⭐⭐'; }
  else if (wpm >= 30 && accuracy >= 85) { rating = 'Gold'; stars = '⭐'; }

  const xpEarned = Math.max(25, Math.floor(wpm * (accuracy / 100) * 1.5));

  useEffect(() => {
    const summary: RunSummary = {
      wpm,
      rawCpm,
      peakBurstWpm,
      accuracy,
      consistency: 95,
      maxStreak,
      peakTurbo,
      mistakes,
      rating: rating as any,
      xpEarned,
      leftThumbRatio: 51,
      rightThumbRatio: 49,
      bookTitle: currentPassage?.sourceTitle || 'Public Corpus 6-Line Sprint',
      duration: timeElapsed,
      timestamp: Date.now(),
    };
    recordRun(summary);
  }, []);

  return (
    <View style={styles.screenWrapper}>
      <ConfettiCannon />
      <View style={[styles.screenContainer, { paddingTop: insets.top + 20, paddingBottom: insets.bottom + 16 }]}>
        <ScrollView showsVerticalScrollIndicator={false} contentContainerStyle={{ paddingVertical: 10 }}>
          {/* Duolingo Trophy Banner */}
          <View style={{ alignItems: 'center', marginBottom: 16 }}>
            <Text style={{ fontSize: 44, marginBottom: 4 }}>{stars}</Text>
            <View style={[styles.toggleBadge, { borderColor: theme.colors.actionYellow, backgroundColor: theme.colors.surfaceElevated, marginBottom: 8 }]}>
              <Text style={[styles.toggleBadgeText, { color: theme.colors.actionYellow, fontWeight: '900', letterSpacing: 1.2 }]}>
                +{xpEarned} XP EARNED! 💎
              </Text>
            </View>
            <Text style={styles.headerTitle}>CHALLENGE COMPLETE!</Text>
            <Text style={styles.headerSubtitle}>{currentPassage?.sourceTitle} • 6 Lines Finished</Text>
          </View>

          {/* Primary Speed & Accuracy Metrics */}
          <View style={styles.statGrid}>
            <StatBadge label="Speed" value={`${wpm} WPM`} theme={theme} highlight />
            <StatBadge label="Accuracy" value={`${accuracy}%`} theme={theme} />
            <StatBadge label="Max Streak" value={`${maxStreak}x`} theme={theme} />
          </View>

          <View style={styles.statGrid}>
            <StatBadge label="Raw CPM" value={`${rawCpm}`} theme={theme} />
            <StatBadge label="Peak Burst" value={`${peakBurstWpm} WPM`} theme={theme} />
            <StatBadge label="Time" value={`${timeElapsed}s`} theme={theme} />
          </View>

          {/* Cheerful Callouts */}
          <View style={[styles.graphCard, { marginVertical: 12, alignItems: 'center' }]}>
            <Text style={[styles.statLabel, { color: theme.colors.correct, fontSize: 13, marginBottom: 4 }]}>
              🎉 {rating.toUpperCase()} RATING ACHIEVED!
            </Text>
            <Text style={[styles.headerSubtitle, { textAlign: 'center' }]}>
              {mistakes === 0 ? 'Flawless run with 0 mistakes!' : `Overcame ${mistakes} typos with steady flow.`}
            </Text>
          </View>

          {/* Bubbly Tactile Actions */}
          <View style={{ gap: 10, marginTop: 14 }}>
            <Button
              label="NEXT 6-LINE CHALLENGE ⚡"
              variant="primary"
              onPress={() => {
                useGameStore.getState().startNewChallenge();
                router.replace('/game');
              }}
              theme={theme}
              style={{ minHeight: 60 }}
            />
            <Button
              label="RETURN TO DASHBOARD"
              variant="secondary"
              onPress={() => router.replace('/')}
              theme={theme}
            />
          </View>
        </ScrollView>
      </View>
    </View>
  );
}
