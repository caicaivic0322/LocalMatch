import React, { useEffect, useState } from 'react';
import { View, Text, TextInput, Button, StyleSheet, ScrollView } from 'react-native';

import { fetchProfile, updateProfile } from '../../api/client';
import { useProfileStore } from '../../state/store';

const defaultInterests = [
  { id: 1, name: '美食探索' },
  { id: 2, name: '户外徒步' },
  { id: 3, name: '摄影' },
  { id: 4, name: '桌游' }
];

export const ProfileSetupScreen: React.FC<any> = ({ navigation }) => {
  const markCompleted = useProfileStore((state) => state.markCompleted);
  const [displayName, setDisplayName] = useState('');
  const [interests, setInterests] = useState<number[]>([]);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchProfile().then((response) => {
      const profile = response.data.profile;
      if (profile) {
        setDisplayName(profile.display_name);
        setInterests(profile.interest_tag_ids ?? []);
      }
    });
  }, []);

  const toggleInterest = (id: number) => {
    setInterests((prev) => (prev.includes(id) ? prev.filter((x) => x !== id) : [...prev, id]));
  };

  const onSubmit = async () => {
    if (interests.length < 3) {
      setError('至少选择 3 个兴趣标签');
      return;
    }
    await updateProfile({
      display_name: displayName,
      birth_year: 1995,
      gender: 'prefer_not',
      bio: '',
      city_id: 1,
      search_radius_km: 10,
      interest_tag_ids: interests
    });
    markCompleted();
    navigation.replace('Main');
  };

  return (
    <ScrollView contentContainerStyle={styles.container}>
      <Text style={styles.title}>完善资料</Text>
      <TextInput
        placeholder="昵称"
        accessibilityLabel="昵称"
        style={styles.input}
        value={displayName}
        onChangeText={setDisplayName}
      />
      <Text style={styles.subtitle}>选择兴趣 (至少 3 项)</Text>
      {defaultInterests.map((interest) => (
        <Button
          key={interest.id}
          accessibilityLabel={interest.name}
          title={`${interests.includes(interest.id) ? '✓ ' : ''}${interest.name}`}
          onPress={() => toggleInterest(interest.id)}
        />
      ))}
      {error ? <Text style={styles.error}>{error}</Text> : null}
      <Button title="完成" onPress={onSubmit} accessibilityLabel="完成资料" />
    </ScrollView>
  );
};

const styles = StyleSheet.create({
  container: { flexGrow: 1, padding: 24, gap: 12 },
  title: { fontSize: 24, fontWeight: 'bold' },
  subtitle: { fontSize: 16, marginTop: 12 },
  input: { borderWidth: 1, borderColor: '#ccc', padding: 12, borderRadius: 6 },
  error: { color: 'red' }
});
