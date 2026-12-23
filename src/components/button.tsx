import React from 'react';
import { Pressable, Text, ViewStyle } from 'react-native';
import Animated, { useSharedValue, useAnimatedStyle, withSpring } from 'react-native-reanimated';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';
import { triggerSubtleHaptic } from '../engine/haptics';

interface ButtonProps {
  label: string;
  onPress: () => void;
  theme: AppTheme;
  variant?: 'primary' | 'secondary' | 'yellow' | 'blue';
  subtitle?: string;
  style?: ViewStyle;
}

const AnimatedPressable = Animated.createAnimatedComponent(Pressable);

export const Button: React.FC<ButtonProps> = ({
  label,
  onPress,
  theme,
  variant = 'primary',
  subtitle,
  style,
}) => {
  const styles = createAppStyles(theme);
  const translateY = useSharedValue(0);

  const animatedStyle = useAnimatedStyle(() => ({
    transform: [{ translateY: translateY.value }],
  }));

  const handlePressIn = () => {
    translateY.value = withSpring(4, { damping: 15 });
  };

  const handlePressOut = () => {
    translateY.value = withSpring(0, { damping: 15 });
  };

  const handlePress = () => {
    triggerSubtleHaptic();
    onPress();
  };

  let btnStyle = styles.button3DPrimary;
  let textColor = '#FFFFFF';

  if (variant === 'secondary') {
    btnStyle = styles.button3DSecondary;
    textColor = theme.colors.textPrimary;
  } else if (variant === 'yellow') {
    btnStyle = [
      styles.button3DPrimary,
      { backgroundColor: theme.colors.actionYellow, borderBottomColor: theme.colors.actionYellowShadow },
    ] as any;
    textColor = '#000000';
  } else if (variant === 'blue') {
    btnStyle = [
      styles.button3DPrimary,
      { backgroundColor: theme.colors.actionBlue, borderBottomColor: theme.colors.actionBlueShadow },
    ] as any;
    textColor = '#FFFFFF';
  }

  return (
    <AnimatedPressable
      style={[btnStyle, animatedStyle, style]}
      onPressIn={handlePressIn}
      onPressOut={handlePressOut}
      onPress={handlePress}
    >
      <Text style={[styles.button3DText, { color: textColor }]}>{label}</Text>
      {subtitle && (
        <Text style={[styles.headerSubtitle, { marginTop: 1, fontSize: 11 }]}>{subtitle}</Text>
      )}
    </AnimatedPressable>
  );
};
