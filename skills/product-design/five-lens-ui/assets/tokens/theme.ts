// Five-Lens starter tokens for React Native / Expo. Starting values, not a published standard.
import { Platform, type TextStyle, type ViewStyle } from 'react-native';

export const space = { xxs: 4, xs: 8, sm: 12, md: 16, lg: 24, xl: 32, xxl: 48, xxxl: 64 } as const;
export const target = Platform.select({ ios: 44, default: 48 })!;
export const radius = { sm: 8, md: 16, lg: 24 } as const;

// At most four different sizes on one screen. Leave allowFontScaling on.
type Spec = [size: number, line: number, weight: TextStyle['fontWeight']];
const t = (ios: Spec, android: Spec): TextStyle => {
  const [fontSize, lineHeight, fontWeight] = Platform.OS === 'ios' ? ios : android;
  return { fontSize, lineHeight, fontWeight };
};
export const type = {
  screenTitle: t([34, 41, '700'], [28, 36, '400']),
  sectionTitle: t([20, 25, '600'], [22, 28, '400']),
  rowTitle: t([17, 22, '600'], [16, 24, '500']),
  body: t([17, 22, '400'], [16, 24, '400']),
  secondary: t([15, 20, '400'], [14, 20, '400']),
  caption: t([12, 16, '400'], [12, 16, '400']),
} as const;

// Replace accent and onAccent with the brand's own, then re-check contrast.
export const colors = {
  light: {
    surfaceBase: '#F5F6F7', surfaceRaised: '#FFFFFF', surfaceOverlay: '#FFFFFF',
    textPrimary: '#17191C', textSecondary: '#565B63', textTertiary: '#686E77',
    separator: '#E1E3E7', accent: '#0B6E4F', onAccent: '#FFFFFF',
  },
  dark: {
    surfaceBase: '#0E0F11', surfaceRaised: '#1A1C1F', surfaceOverlay: '#26292D',
    textPrimary: '#F2F3F5', textSecondary: '#B3B8C0', textTertiary: '#989EA8',
    separator: '#2E3237', accent: '#5BD6A8', onAccent: '#04241A',
  },
} as const;

// One light from above: width is always 0. In dark mode the surface tones do this job.
export const elevation: Record<'none' | 'floating' | 'overlay', ViewStyle> = {
  none: {},
  floating: { shadowColor: '#0B1220', shadowOffset: { width: 0, height: 4 }, shadowOpacity: 0.1, shadowRadius: 16, elevation: 3 },
  overlay: { shadowColor: '#0B1220', shadowOffset: { width: 0, height: 12 }, shadowOpacity: 0.16, shadowRadius: 32, elevation: 6 },
};
