import React, { useState } from 'react';
import { View, Text, TextInput, Button, StyleSheet } from 'react-native';
import { NativeStackScreenProps } from '@react-navigation/native-stack';

import { verifyCode } from '../../api/client';
import { useAuthStore } from '../../state/store';

export const CodeVerifyScreen: React.FC<NativeStackScreenProps<any>> = ({ route, navigation }) => {
  const { destination, channel } = route.params;
  const [code, setCode] = useState('');
  const [error, setError] = useState('');
  const setToken = useAuthStore((state) => state.setToken);

  const onSubmit = async () => {
    try {
      const response = await verifyCode(destination, channel, code);
      setToken(response.data.access_token);
      navigation.replace('ProfileSetup');
    } catch (err) {
      setError('验证码错误或已过期');
    }
  };

  return (
    <View style={styles.container}>
      <Text accessibilityRole="header" style={styles.title}>输入验证码</Text>
      <Text accessibilityHint={`验证码已发送到 ${destination}`}>验证码已发送到 {destination}</Text>
      <TextInput
        accessibilityLabel="验证码输入框"
        placeholder="验证码"
        keyboardType="number-pad"
        style={styles.input}
        value={code}
        onChangeText={setCode}
      />
      {error ? <Text style={styles.error}>{error}</Text> : null}
      <Button title="验证" onPress={onSubmit} accessibilityLabel="验证" />
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, justifyContent: 'center', padding: 24 },
  title: { fontSize: 20, marginBottom: 12 },
  input: { borderWidth: 1, borderColor: '#ccc', padding: 12, marginVertical: 12, borderRadius: 6 },
  error: { color: 'red' }
});
