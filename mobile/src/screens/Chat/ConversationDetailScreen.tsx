import React, { useMemo, useState } from 'react';
import { View, Text, TextInput, Button, FlatList, StyleSheet } from 'react-native';

import { sendMessage } from '../../api/client';

export const ConversationDetailScreen: React.FC<any> = ({ route }) => {
  const { matchId } = route.params ?? { matchId: 0 };
  const [input, setInput] = useState('');
  const [messages, setMessages] = useState<any[]>([]);

  const onSend = async () => {
    if (!input.trim()) return;
    const payload = { type: 'text', body_text: input };
    const response = await sendMessage(matchId, payload);
    setMessages((prev) => [...prev, response.data]);
    setInput('');
  };

  const renderItem = ({ item }: any) => (
    <View style={styles.message}>
      <Text>{item.body_text}</Text>
    </View>
  );

  return (
    <View style={styles.container}>
      <FlatList data={messages} keyExtractor={(item, index) => `${item.id}-${index}`} renderItem={renderItem} />
      <View style={styles.inputRow}>
        <TextInput
          style={styles.input}
          placeholder="说点什么吧"
          value={input}
          onChangeText={setInput}
          accessibilityLabel="聊天输入"
        />
        <Button title="发送" onPress={onSend} />
      </View>
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1 },
  message: { padding: 12, borderBottomWidth: 1, borderColor: '#eee' },
  inputRow: { flexDirection: 'row', padding: 12, alignItems: 'center', gap: 12 },
  input: { flex: 1, borderWidth: 1, borderColor: '#ccc', borderRadius: 6, padding: 12 }
});
