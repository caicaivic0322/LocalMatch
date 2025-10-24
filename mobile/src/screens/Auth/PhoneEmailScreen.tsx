import React, { useState } from 'react';
import { View, Text, TextInput, Button, StyleSheet } from 'react-native';
import { NativeStackScreenProps } from '@react-navigation/native-stack';

import { requestCode } from '../../api/client';

export const PhoneEmailScreen: React.FC<NativeStackScreenProps<any>> = ({ navigation }) => {
  const [destination, setDestination] = useState('');
  const [error, setError] = useState('');

  const onSubmit = async () => {
    setError('');
    if (!destination) {
      setError('请输入手机号或邮箱');
      return;
    }
    await requestCode(destination, destination.includes('@') ? 'email' : 'sms');
    navigation.navigate('CodeVerify', { destination, channel: destination.includes('@') ? 'email' : 'sms' });
  };

  return (
    <View style={styles.container}>
      <Text accessible accessibilityRole="header" style={styles.title}>欢迎来到 LocalMatch</Text>
      <TextInput
        accessibilityLabel="手机号或邮箱"
        placeholder="手机号或邮箱"
        style={styles.input}
        value={destination}
        onChangeText={setDestination}
        keyboardType="email-address"
      />
      {error ? <Text style={styles.error}>{error}</Text> : null}
      <Button title="下一步" onPress={onSubmit} accessibilityLabel="下一步" />
    </View>
  );
};

const styles = StyleSheet.create({
  container: { flex: 1, justifyContent: 'center', padding: 24 },
  title: { fontSize: 24, marginBottom: 12 },
  input: { borderWidth: 1, borderColor: '#ccc', padding: 12, marginBottom: 12, borderRadius: 6 },
  error: { color: 'red', marginBottom: 12 }
});
