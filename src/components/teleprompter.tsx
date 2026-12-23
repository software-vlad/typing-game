import React from 'react';
import { View, Text } from 'react-native';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';
import { TurboTier } from '../types/game';

interface TeleprompterProps {
  words: string[];
  activeWordIndex: number;
  inputBuffer: string;
  turboTier: TurboTier;
  theme: AppTheme;
}

export const Teleprompter: React.FC<TeleprompterProps> = ({
  words,
  activeWordIndex,
  inputBuffer,
  turboTier,
  theme,
}) => {
  const styles = createAppStyles(theme);

  const activeDeck = words.slice(activeWordIndex, activeWordIndex + 5);
  const previewDeck = words.slice(activeWordIndex + 5, activeWordIndex + 12);
  const activeWord = words[activeWordIndex] || '';

  const getBorderColor = () => {
    switch (turboTier) {
      case 'star': return theme.colors.turboStar;
      case 'ultra': return theme.colors.turboUltra;
      case 'super': return theme.colors.turboSuper;
      case 'mini': return theme.colors.turboMini;
      default: return theme.colors.border;
    }
  };

  return (
    <View style={[styles.teleprompterContainer, { borderColor: getBorderColor() }]}>
      <View style={styles.activeDeckRow}>
        <View style={[styles.wordBox, styles.wordBoxCurrent]}>
          {activeWord.split('').map((char, cIdx) => {
            let charStyle = [styles.charFont, styles.charMuted];
            const isCaretHere = cIdx === inputBuffer.length;

            if (cIdx < inputBuffer.length) {
              const isMatch = inputBuffer[cIdx] === char;
              charStyle = [styles.charFont, isMatch ? styles.charCorrect : styles.charError];
            }

            return (
              <React.Fragment key={`char-${cIdx}`}>
                {isCaretHere && <View style={styles.caret} />}
                <Text style={charStyle}>{char}</Text>
              </React.Fragment>
            );
          })}
          {inputBuffer.length >= activeWord.length && <View style={styles.caret} />}
        </View>

        {activeDeck.slice(1).map((w, wIdx) => (
          <View key={`active-w-${wIdx}`} style={styles.wordBox}>
            <Text style={[styles.charFont, styles.charMuted]}>{w}</Text>
          </View>
        ))}
      </View>

      <View style={styles.previewDeckRow}>
        {previewDeck.map((w, pIdx) => (
          <Text
            key={`prev-w-${pIdx}`}
            style={[styles.charFont, styles.charMuted, { fontSize: 20 }]}
          >
            {w}
          </Text>
        ))}
      </View>
    </View>
  );
};
