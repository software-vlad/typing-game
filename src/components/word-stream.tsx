import React from 'react';
import { View, Text } from 'react-native';
import { AppTheme } from '../styles/theme';
import { createAppStyles } from '../styles/styles';
import { WordStatus } from '../types/game';

interface WordStreamProps {
  words: string[];
  wordStatuses: WordStatus[];
  activeWordIndex: number;
  inputBuffer: string;
  theme: AppTheme;
}

export const WordStream: React.FC<WordStreamProps> = ({
  words,
  wordStatuses,
  activeWordIndex,
  inputBuffer,
  theme,
}) => {
  const styles = createAppStyles(theme);

  // Render a moving window of words around active word
  const startIdx = Math.max(0, activeWordIndex - 4);
  const endIdx = Math.min(words.length, activeWordIndex + 22);
  const visibleWords = words.slice(startIdx, endIdx);

  return (
    <View style={styles.paragraphFlow}>
      {visibleWords.map((word, relIdx) => {
        const actualIdx = startIdx + relIdx;
        const isCurrent = actualIdx === activeWordIndex;
        const isPast = actualIdx < activeWordIndex;
        const pastStatus = wordStatuses[actualIdx];

        if (isCurrent) {
          return (
            <View key={`word-${actualIdx}`} style={[styles.wordBox, styles.wordBoxCurrent]}>
              {word.split('').map((char, charIdx) => {
                let charStyle = [styles.charFont, styles.charMuted];
                const isCaretHere = charIdx === inputBuffer.length;

                if (charIdx < inputBuffer.length) {
                  const isMatch = inputBuffer[charIdx] === char;
                  charStyle = [styles.charFont, isMatch ? styles.charCorrect : styles.charError];
                }

                return (
                  <React.Fragment key={`char-${charIdx}`}>
                    {isCaretHere && <View style={styles.caret} />}
                    <Text style={charStyle}>{char}</Text>
                  </React.Fragment>
                );
              })}
              {/* Caret at end of word */}
              {inputBuffer.length >= word.length && <View style={styles.caret} />}
            </View>
          );
        }

        if (isPast) {
          const isCorrect = pastStatus === 'correct';
          return (
            <View
              key={`word-${actualIdx}`}
              style={[styles.wordBox, !isCorrect ? styles.wordBoxError : null]}
            >
              <Text
                style={[
                  styles.charFont,
                  isCorrect ? styles.charCorrect : styles.charError,
                  !isCorrect ? { textDecorationLine: 'line-through' } : null,
                ]}
              >
                {word}
              </Text>
            </View>
          );
        }

        // Future upcoming words
        return (
          <View key={`word-${actualIdx}`} style={styles.wordBox}>
            <Text style={[styles.charFont, styles.charMuted]}>{word}</Text>
          </View>
        );
      })}
    </View>
  );
};
