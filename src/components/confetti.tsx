import React, { useEffect } from 'react';
import { View, Text, StyleSheet, Dimensions } from 'react-native';
import Animated, { useSharedValue, useAnimatedStyle, withTiming, withDelay, Easing } from 'react-native-reanimated';

const CONFETTI_COLORS = ['#58CC02', '#FFC800', '#FF4B72', '#1CB0F6', '#CE82FF', '#FF9600'];
const { width: SCREEN_WIDTH } = Dimensions.get('window');

interface ConfettiPieceProps {
  index: number;
}

const ConfettiPiece: React.FC<ConfettiPieceProps> = ({ index }) => {
  const startX = Math.random() * SCREEN_WIDTH;
  const targetX = startX + (Math.random() * 140 - 70);
  const color = CONFETTI_COLORS[index % CONFETTI_COLORS.length];
  const size = 10 + Math.random() * 10;
  const isStar = index % 3 === 0;

  const posY = useSharedValue(-40);
  const posX = useSharedValue(startX);
  const rot = useSharedValue(0);
  const opac = useSharedValue(1);

  useEffect(() => {
    const delay = Math.random() * 300;
    posY.value = withDelay(
      delay,
      withTiming(750, { duration: 2000 + Math.random() * 600, easing: Easing.out(Easing.quad) })
    );
    posX.value = withDelay(delay, withTiming(targetX, { duration: 2200 }));
    rot.value = withDelay(delay, withTiming(1080, { duration: 2200 }));
    opac.value = withDelay(1600, withTiming(0, { duration: 600 }));
  }, []);

  const animStyle = useAnimatedStyle(() => ({
    transform: [
      { translateX: posX.value },
      { translateY: posY.value },
      { rotate: `${rot.value}deg` },
    ],
    opacity: opac.value,
  }));

  if (isStar) {
    return (
      <Animated.View style={[{ position: 'absolute', top: 0, left: 0 }, animStyle]}>
        <Text style={{ fontSize: size, color }}>★</Text>
      </Animated.View>
    );
  }

  return (
    <Animated.View
      style={[
        {
          position: 'absolute',
          top: 0,
          left: 0,
          width: size,
          height: size * 1.5,
          backgroundColor: color,
          borderRadius: 3,
        },
        animStyle,
      ]}
    />
  );
};

export const ConfettiCannon: React.FC = () => {
  const pieces = Array.from({ length: 50 });
  return (
    <View pointerEvents="none" style={StyleSheet.absoluteFill}>
      {pieces.map((_, i) => (
        <ConfettiPiece key={`confetti-${i}`} index={i} />
      ))}
    </View>
  );
};
