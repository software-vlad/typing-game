import React from 'react';
import { View, Text } from 'react-native';
import Animated, { useSharedValue, useAnimatedStyle, withSpring } from 'react-native-reanimated';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';
import { Button } from './button';

interface WelcomeModalProps {
  visible: boolean;
  onDismiss: () => void;
  theme: AppTheme;
}

export const WelcomeModal: React.FC<WelcomeModalProps> = ({ visible, onDismiss, theme }) => {
  const styles = createAppStyles(theme);
  const scale = useSharedValue(0.88);

  React.useEffect(() => {
    if (visible) {
      scale.value = withSpring(1, { damping: 14 });
    }
  }, [visible]);

  const animStyle = useAnimatedStyle(() => ({
    transform: [{ scale: scale.value }],
  }));

  if (!visible) return null;

  return (
    <View style={styles.modalBackdrop}>
      <Animated.View style={[styles.modalCard, animStyle]}>
        <Text style={{ fontSize: 50, marginBottom: 4 }}>🎈</Text>
        <Text style={styles.headerTitle}>Welcome to Thumby!</Text>
        <Text style={[styles.headerSubtitle, { textAlign: 'center', marginVertical: 8 }]}>
          The joyful papercraft dual-thumb typing adventure.
        </Text>

        <View style={{ width: '100%', gap: 10, marginVertical: 14 }}>
          <View style={[styles.toggleBadge, { flexDirection: 'row', alignItems: 'center', gap: 10, paddingVertical: 10 }]}>
            <Text style={{ fontSize: 24 }}>📜</Text>
            <View style={{ flex: 1 }}>
              <Text style={[styles.toggleBadgeText, { color: theme.colors.textPrimary, fontWeight: '900' }]}>
                Real Literature Sprints
              </Text>
              <Text style={[styles.headerSubtitle, { fontSize: 11 }]}>
                Type random 6-line contiguous passages from timeless classics.
              </Text>
            </View>
          </View>

          <View style={[styles.toggleBadge, { flexDirection: 'row', alignItems: 'center', gap: 10, paddingVertical: 10 }]}>
            <Text style={{ fontSize: 24 }}>🏎️</Text>
            <View style={{ flex: 1 }}>
              <Text style={[styles.toggleBadgeText, { color: theme.colors.textPrimary, fontWeight: '900' }]}>
                Mario Kart Drift Combos
              </Text>
              <Text style={[styles.headerSubtitle, { fontSize: 11 }]}>
                Hold streaks to unlock Mini-Turbos, Flame Boosts, and Star Power!
              </Text>
            </View>
          </View>

          <View style={[styles.toggleBadge, { flexDirection: 'row', alignItems: 'center', gap: 10, paddingVertical: 10 }]}>
            <Text style={{ fontSize: 24 }}>📊</Text>
            <View style={{ flex: 1 }}>
              <Text style={[styles.toggleBadgeText, { color: theme.colors.textPrimary, fontWeight: '900' }]}>
                Global Typist Benchmarks
              </Text>
              <Text style={[styles.headerSubtitle, { fontSize: 11 }]}>
                Track where your WPM velocity ranks in the real world.
              </Text>
            </View>
          </View>
        </View>

        <Button
          label="LET'S GET TYPING! 🚀"
          variant="primary"
          onPress={onDismiss}
          theme={theme}
          style={{ width: '100%', minHeight: 56, marginTop: 4 }}
        />
      </Animated.View>
    </View>
  );
};
