import React from 'react';
import { View, Text, StyleSheet } from 'react-native';

export const ConversationListScreen: React.FC = () => (
  <View style={styles.container}>
    <Text>暂无匹配，去发现新缘分吧</Text>
  </View>
);

const styles = StyleSheet.create({
  container: { flex: 1, justifyContent: 'center', alignItems: 'center' }
});
