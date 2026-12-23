import React from 'react';
import { View, Text, ScrollView, Pressable } from 'react-native';
import { useRouter } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { useProfileStore } from '../src/store/profile-store';
import { useGameStore } from '../src/store/game-store';
import { darkTheme, lightTheme } from '../src/styles/theme';
import { createAppStyles } from '../src/styles/styles';
import { Button } from '../src/components/button';
import { StatBadge } from '../src/components/stat-badge';
import { SpeedGraph } from '../src/components/speed-graph';
import { BenchmarkCard } from '../src/components/benchmark-card';
import { WelcomeModal } from '../src/components/welcome-modal';
import { CorpusBook } from '../src/types/game';

const BOOKS: { id: CorpusBook; title: string; author: string }[] = [
  { id: 'sherlock', title: '🕵️ Sherlock Holmes', author: 'Conan Doyle' },
  { id: 'alice', title: '🐇 Alice in Wonderland', author: 'Lewis Carroll' },
  { id: 'aurelius', title: '🏛️ Meditations', author: 'Marcus Aurelius' },
  { id: 'frankenstein', title: '⚡ Frankenstein', author: 'Mary Shelley' },
  { id: 'pride_prejudice', title: '📖 Pride & Prejudice', author: 'Jane Austen' },
  { id: 'dracula', title: '🧛 Dracula', author: 'Bram Stoker' },
  { id: 'verne', title: '🌊 20,000 Leagues Under Sea', author: 'Jules Verne' },
];

export default function HomeScreen() {
  const router = useRouter();
  const insets = useSafeAreaInsets();
  const {
    themeMode,
    selectedBook,
    setBook,
    totalXp,
    bestWpm,
    averageAccuracy,
    includePunctuation,
    strictCaps,
    showWelcome,
    history,
    togglePunctuation,
    toggleStrictCaps,
    dismissWelcome,
    openWelcome,
  } = useProfileStore();

  const theme = themeMode === 'dark' ? darkTheme : lightTheme;
  const styles = createAppStyles(theme);
  const startNewChallenge = useGameStore((s) => s.startNewChallenge);

  const handleLaunchChallenge = (bookKey?: CorpusBook) => {
    if (bookKey) setBook(bookKey);
    startNewChallenge();
    router.push('/game');
  };

  return (
    <View style={styles.screenWrapper}>
      {/* Animated Welcome / Tour Modal */}
      <WelcomeModal
        visible={showWelcome}
        onDismiss={dismissWelcome}
        theme={theme}
      />

      <View style={[styles.screenContainer, { paddingTop: insets.top + 14, paddingBottom: insets.bottom + 12 }]}>
        <ScrollView showsVerticalScrollIndicator={false} contentContainerStyle={{ paddingVertical: 4 }}>
          {/* Top Bar */}
          <View style={styles.rowBetween}>
            <View>
              <Text style={styles.headerTitle}>Thumby 🎈</Text>
              <Text style={styles.headerSubtitle}>Papercraft Dual-Thumb Typing Arena</Text>
            </View>
            <View style={{ flexDirection: 'row', gap: 6, alignItems: 'center' }}>
              <Pressable
                style={[styles.toggleBadge, { borderColor: theme.colors.actionYellow, backgroundColor: theme.colors.surface, paddingHorizontal: 10 }]}
                onPress={openWelcome}
              >
                <Text style={[styles.toggleBadgeText, { color: theme.colors.actionYellow, fontWeight: '900', fontSize: 11 }]}>
                  Tour 💡
                </Text>
              </Pressable>
              <View style={[styles.toggleBadge, { borderColor: theme.colors.primaryBtn, backgroundColor: theme.colors.surface, paddingHorizontal: 10 }]}>
                <Text style={[styles.toggleBadgeText, { color: theme.colors.primaryBtn, fontWeight: '900', fontSize: 11 }]}>
                  💎 {totalXp} XP
                </Text>
              </View>
              <Button
                label="⚙"
                variant="secondary"
                onPress={() => router.push('/settings')}
                theme={theme}
                style={{ minHeight: 38, width: 40, paddingHorizontal: 0 }}
              />
            </View>
          </View>

          {/* Core Velocity HUD */}
          <View style={[styles.statGrid, { marginVertical: 10 }]}>
            <StatBadge label="Top Velocity" value={`${bestWpm} WPM`} theme={theme} highlight />
            <StatBadge label="Accuracy" value={`${averageAccuracy}%`} theme={theme} />
            <StatBadge label="Sprints" value={`${history.length}`} theme={theme} />
          </View>

          {/* Quick Syntax Toggles */}
          <View style={styles.toggleControlBar}>
            <Pressable
              style={[styles.toggleBadge, includePunctuation ? styles.toggleBadgeActive : null]}
              onPress={togglePunctuation}
            >
              <Text style={[styles.toggleBadgeText, includePunctuation ? styles.toggleBadgeTextActive : null]}>
                {includePunctuation ? '🔤 Punctuation: FULL' : '⚡ Punctuation: OFF'}
              </Text>
            </Pressable>

            <Pressable
              style={[styles.toggleBadge, strictCaps ? styles.toggleBadgeActive : null]}
              onPress={toggleStrictCaps}
            >
              <Text style={[styles.toggleBadgeText, strictCaps ? styles.toggleBadgeTextActive : null]}>
                {strictCaps ? '🔡 Case: STRICT' : '🔡 Case: LOWER'}
              </Text>
            </Pressable>
          </View>

          {/* PRIMARY HERO CALL TO ACTION */}
          <View style={{ marginVertical: 10 }}>
            <Button
              label="🎲 INSTANT 6-LINE SPRINT"
              variant="yellow"
              onPress={() => handleLaunchChallenge()}
              theme={theme}
              style={{ minHeight: 62 }}
            />
          </View>

          {/* LITERATURE UNIVERSES */}
          <Text style={[styles.statLabel, { marginVertical: 6, textAlign: 'center' }]}>
            SELECT A BOOK UNIVERSE
          </Text>

          <View style={{ gap: 7 }}>
            {BOOKS.map((b) => (
              <Button
                key={b.id}
                label={b.title}
                subtitle={`Contiguous 6-line prose by ${b.author}`}
                variant={selectedBook === b.id ? 'primary' : 'secondary'}
                onPress={() => handleLaunchChallenge(b.id)}
                theme={theme}
              />
            ))}
          </View>

          {/* BOTTOM SECTION: BENCHMARKS & COMPACT SPEED GRAPH */}
          <View style={{ marginTop: 18 }}>
            <BenchmarkCard bestWpm={bestWpm} theme={theme} />
            <SpeedGraph history={history} theme={theme} />
          </View>
        </ScrollView>
      </View>
    </View>
  );
}
