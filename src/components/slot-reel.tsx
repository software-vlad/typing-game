import React, { useState } from 'react';
import { View, Text } from 'react-native';
import Animated, { useSharedValue, useAnimatedStyle, withSpring, withSequence, withTiming } from 'react-native-reanimated';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';
import { Button } from './button';
import { triggerJackpotHaptic, triggerKeyHaptic } from '../engine/haptics';
import { soundEngine } from '../engine/audio';

const SYMBOLS = ['💎', '⚡', '🔥', '👑', '🍒', '7️⃣'];

interface SlotReelProps {
  theme: AppTheme;
  onSpinComplete: (multiplierWon: number) => void;
}

export const SlotReel: React.FC<SlotReelProps> = ({ theme, onSpinComplete }) => {
  const styles = createAppStyles(theme);
  const [reels, setReels] = useState(['7️⃣', '7️⃣', '7️⃣']);
  const [isSpinning, setIsSpinning] = useState(false);
  const [hasSpun, setHasSpun] = useState(false);

  const reelAnimY = useSharedValue(0);

  const animatedReelStyle = useAnimatedStyle(() => ({
    transform: [{ translateY: reelAnimY.value }],
  }));

  const spin = () => {
    if (isSpinning || hasSpun) return;
    setIsSpinning(true);
    triggerKeyHaptic();

    reelAnimY.value = withSequence(
      withTiming(-18, { duration: 120 }),
      withTiming(18, { duration: 120 }),
      withSpring(0, { damping: 12 })
    );

    let counter = 0;
    const interval = setInterval(() => {
      setReels([
        SYMBOLS[Math.floor(Math.random() * SYMBOLS.length)],
        SYMBOLS[Math.floor(Math.random() * SYMBOLS.length)],
        SYMBOLS[Math.floor(Math.random() * SYMBOLS.length)],
      ]);
      counter++;
      soundEngine.playKeypress(counter);

      if (counter > 15) {
        clearInterval(interval);
        const finalPicks = [
          SYMBOLS[Math.floor(Math.random() * SYMBOLS.length)],
          SYMBOLS[Math.floor(Math.random() * SYMBOLS.length)],
          SYMBOLS[Math.floor(Math.random() * SYMBOLS.length)],
        ];

        if (Math.random() < 0.4) {
          finalPicks[1] = finalPicks[0];
          finalPicks[2] = finalPicks[0];
        }

        setReels(finalPicks);
        setIsSpinning(false);
        setHasSpun(true);

        const isJackpot = finalPicks[0] === finalPicks[1] && finalPicks[1] === finalPicks[2];
        if (isJackpot) {
          soundEngine.playDing();
          triggerJackpotHaptic();
          onSpinComplete(3.0);
        } else {
          onSpinComplete(1.5);
        }
      }
    }, 80);
  };

  return (
    <View style={styles.slotMachineBox}>
      <Text style={[styles.statLabel, { color: theme.colors.feverGold, fontSize: 13 }]}>
        🎰 CASINO MULTIPLIER REEL
      </Text>

      <View style={styles.slotRow}>
        {reels.map((symbol, idx) => (
          <View key={`reel-${idx}`} style={styles.slotReelContainer}>
            <Animated.Text style={[styles.slotReelSymbol, animatedReelStyle]}>
              {symbol}
            </Animated.Text>
          </View>
        ))}
      </View>

      {!hasSpun ? (
        <Button
          label={isSpinning ? 'SPINNING...' : 'SPIN FOR BONUS GEMS'}
          onPress={spin}
          theme={theme}
          style={{ width: 240, marginTop: 4 }}
        />
      ) : (
        <Text style={[styles.multiplierText, { color: theme.colors.correct, marginTop: 4 }]}>
          ✓ BONUS REWARD COLLECTED
        </Text>
      )}
    </View>
  );
};
