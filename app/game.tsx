import React, { useEffect, useRef, useState } from 'react';
import { View, TextInput, Text, Pressable, Platform } from 'react-native';
import Animated, { useSharedValue, useAnimatedStyle, withSequence, withTiming, withRepeat } from 'react-native-reanimated';
import { useRouter } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { useProfileStore } from '../src/store/profile-store';
import { useGameStore } from '../src/store/game-store';
import { darkTheme, lightTheme } from '../src/styles/theme';
import { createAppStyles } from '../src/styles/styles';
import { Teleprompter } from '../src/components/teleprompter';
import { StatBadge } from '../src/components/stat-badge';
import { TurboMeter } from '../src/components/turbo-meter';
import { Button } from '../src/components/button';
import { ConfettiCannon } from '../src/components/confetti';
import { ResultsModal } from '../src/components/results-modal';

export default function GameScreen() {
  const router = useRouter();
  const insets = useSafeAreaInsets();
  const inputRef = useRef<TextInput>(null);
  const [isFocused, setIsFocused] = useState(true);

  const { themeMode } = useProfileStore();
  const theme = themeMode === 'dark' ? darkTheme : lightTheme;
  const styles = createAppStyles(theme);

  const {
    status,
    currentPassage,
    words,
    wordIndex,
    inputBuffer,
    wpm,
    rawCpm,
    accuracy,
    streak,
    turboTier,
    activePowerupText,
    timeElapsed,
    mistakes,
    lastSummary,
    handleInput,
    tickTimer,
    startNewChallenge,
    resetGame,
  } = useGameStore();

  const shakeX = useSharedValue(0);
  const floatY = useSharedValue(0);
  const prevMistakesRef = useRef(mistakes);

  useEffect(() => {
    if (mistakes > prevMistakesRef.current) {
      shakeX.value = withSequence(
        withTiming(-9, { duration: 35 }),
        withTiming(9, { duration: 35 }),
        withTiming(-5, { duration: 35 }),
        withTiming(5, { duration: 35 }),
        withTiming(0, { duration: 35 })
      );
    }
    prevMistakesRef.current = mistakes;
  }, [mistakes]);

  useEffect(() => {
    if (streak >= 10) {
      floatY.value = withRepeat(
        withSequence(
          withTiming(-4, { duration: 300 }),
          withTiming(4, { duration: 300 })
        ),
        -1,
        true
      );
    } else {
      floatY.value = withTiming(0, { duration: 150 });
    }
  }, [streak]);

  const animatedDeckStyle = useAnimatedStyle(() => ({
    transform: [
      { translateX: shakeX.value },
      { translateY: floatY.value },
    ],
  }));

  const focusInput = () => {
    inputRef.current?.focus();
    setIsFocused(true);
  };

  useEffect(() => {
    const timer = setTimeout(focusInput, 60);
    return () => clearTimeout(timer);
  }, []);

  useEffect(() => {
    if (Platform.OS === 'web' && typeof window !== 'undefined') {
      const handleKeyDown = (e: KeyboardEvent) => {
        if (e.key === 'Backspace' && document.activeElement !== inputRef.current) {
          e.preventDefault();
          inputRef.current?.focus();
        }
        if (e.code === 'Space' && e.target === document.body) {
          e.preventDefault();
        }
      };
      window.addEventListener('keydown', handleKeyDown);
      return () => window.removeEventListener('keydown', handleKeyDown);
    }
  }, []);

  useEffect(() => {
    if (status !== 'running') return;
    const interval = setInterval(tickTimer, 1000);
    return () => clearInterval(interval);
  }, [status]);

  return (
    <View style={styles.screenWrapper}>
      {status === 'finished' && lastSummary && (
        <>
          <ConfettiCannon />
          <ResultsModal
            summary={lastSummary}
            onNext={() => startNewChallenge()}
            onHome={() => {
              resetGame();
              router.replace('/');
            }}
            theme={theme}
          />
        </>
      )}

      <Pressable
        style={[styles.screenContainer, { paddingTop: insets.top + 8, paddingBottom: insets.bottom + 8 }]}
        onPress={focusInput}
      >
        {activePowerupText && (
          <View style={[styles.powerupToast, { backgroundColor: theme.colors.surfaceElevated, borderColor: theme.colors.actionYellow }]}>
            <Text style={styles.powerupToastText}>{activePowerupText}</Text>
          </View>
        )}

        <TextInput
          ref={inputRef}
          value={inputBuffer}
          onChangeText={handleInput}
          onFocus={() => setIsFocused(true)}
          onBlur={() => setIsFocused(false)}
          autoFocus
          autoCorrect={false}
          autoCapitalize="none"
          spellCheck={false}
          keyboardType="ascii-capable"
          style={{ position: 'absolute', opacity: 0.01, width: '100%', height: 40, bottom: 0 }}
        />

        <View style={styles.statGrid}>
          <StatBadge label="Speed" value={`${wpm} WPM`} theme={theme} highlight />
          <StatBadge label="Raw CPM" value={`${rawCpm}`} theme={theme} />
          <StatBadge label="Accuracy" value={`${accuracy}%`} theme={theme} />
          <StatBadge label="Progress" value={`${wordIndex + 1}/${words.length}`} theme={theme} />
          <StatBadge label="Elapsed" value={`${timeElapsed}s`} theme={theme} />
        </View>

        <TurboMeter streak={streak} tier={turboTier} theme={theme} />

        <View style={[styles.rowBetween, { marginVertical: 4 }]}>
          <Text style={[styles.statLabel, { color: theme.colors.actionYellow, fontSize: 11 }]}>
            {currentPassage?.sourceTitle.toUpperCase()} (6 RANDOM LINES)
          </Text>
          <Button
            label="🎲 REROLL"
            variant="secondary"
            onPress={() => startNewChallenge()}
            theme={theme}
            style={{ minHeight: 34, paddingHorizontal: 12 }}
          />
        </View>

        <Animated.View style={[{ flex: 1, justifyContent: 'center' }, animatedDeckStyle]}>
          {!isFocused && status !== 'finished' && (
            <Pressable style={styles.focusOverlay} onPress={focusInput}>
              <Text style={styles.focusText}>TAP SCREEN TO FOCUS KEYBOARD</Text>
            </Pressable>
          )}

          <Teleprompter
            words={words}
            activeWordIndex={wordIndex}
            inputBuffer={inputBuffer}
            turboTier={turboTier}
            theme={theme}
          />

          <Text style={[styles.headerSubtitle, { textAlign: 'center', marginTop: 10 }]}>
            Type all 6 lines • Completes automatically on the last word! 🎉
          </Text>
        </Animated.View>
      </Pressable>
    </View>
  );
}
