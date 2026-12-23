import React from 'react';
import { View, Text } from 'react-native';
import { useRouter } from 'expo-router';
import { useSafeAreaInsets } from 'react-native-safe-area-context';
import { useProfileStore } from '../src/store/profile-store';
import { darkTheme, lightTheme } from '../src/styles/theme';
import { createAppStyles } from '../src/styles/styles';
import { Button } from '../src/components/button';

export default function SettingsScreen() {
  const router = useRouter();
  const insets = useSafeAreaInsets();
  const { themeMode, toggleTheme, includePunctuation, togglePunctuation, strictCaps, toggleStrictCaps, openWelcome } = useProfileStore();
  const theme = themeMode === 'dark' ? darkTheme : lightTheme;
  const styles = createAppStyles(theme);

  return (
    <View style={styles.screenWrapper}>
      <View style={[styles.screenContainer, { paddingTop: insets.top + 24, paddingBottom: insets.bottom + 12 }]}>
        <View style={styles.rowBetween}>
          <Text style={styles.headerTitle}>Studio Preferences</Text>
          <Button
            label="Close"
            variant="secondary"
            onPress={() => router.back()}
            theme={theme}
            style={{ minHeight: 38, paddingHorizontal: 16 }}
          />
        </View>

        <View style={{ marginVertical: theme.spacing.lg }}>
          <Text style={[styles.statLabel, { marginBottom: 8 }]}>INTERFACE THEME</Text>
          <Button
            label={`Current Theme: ${themeMode === 'dark' ? 'Blueberry Night (Dark)' : 'Vanilla Cardstock (Light)'}`}
            onPress={toggleTheme}
            theme={theme}
          />
        </View>

        <View style={{ marginVertical: theme.spacing.sm, gap: 10 }}>
          <Text style={[styles.statLabel, { marginBottom: 4 }]}>TYPING ENGINE PREFERENCES</Text>
          <Button
            label={`Punctuation Mode: ${includePunctuation ? 'FULL PUNCTUATION' : 'ALPHA ONLY (OFF)'}`}
            variant="secondary"
            onPress={togglePunctuation}
            theme={theme}
          />
          <Button
            label={`Case Sensitivity: ${strictCaps ? 'STRICT CAPS' : 'LOWERCASE ONLY'}`}
            variant="secondary"
            onPress={toggleStrictCaps}
            theme={theme}
          />
          <Button
            label="REPLAY WELCOME TOUR 🎈"
            variant="yellow"
            onPress={() => {
              openWelcome();
              router.back();
            }}
            theme={theme}
          />
        </View>
      </View>
    </View>
  );
}
