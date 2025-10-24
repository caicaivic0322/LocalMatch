import React from 'react';
import { View, Text, StyleSheet } from 'react-native';

export const MatchesScreen: React.FC = () => (
  <View style={styles.container}>
    <Text>匹配列表即将上线</Text>
  </View>
);

const styles = StyleSheet.create({
  container: { flex: 1, justifyContent: 'center', alignItems: 'center' }
});
