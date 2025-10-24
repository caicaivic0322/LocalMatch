import React, { useEffect } from 'react';
import { View, Text, FlatList, RefreshControl, Button, StyleSheet } from 'react-native';
import { useQuery } from '@tanstack/react-query';

import { fetchDiscovery, likeUser } from '../../api/client';
import { useDiscoveryStore } from '../../state/discoveryStore';

export const DiscoverListScreen: React.FC = () => {
  const { data, isLoading, refetch } = useQuery(['discovery'], async () => {
    const response = await fetchDiscovery();
    return response.data.items ?? [];
  });
  const { cache, setCache } = useDiscoveryStore();

  useEffect(() => {
    if (data) {
      setCache(data);
    }
  }, [data, setCache]);

  const items = data ?? cache;

  const onLike = async (userId: string) => {
    await likeUser(userId);
    await refetch();
  };

  const renderItem = ({ item }: any) => (
    <View style={styles.card} accessibilityHint={`匹配度 ${item.match_score}`}>
      <Text style={styles.name}>{item.display_name}</Text>
      <Text>城市: {item.city}</Text>
      <Text>兴趣: {item.interests.join(', ')}</Text>
      <Button title="喜欢" onPress={() => onLike(item.user_id)} />
    </View>
  );

  if (isLoading && !items.length) {
    return <Text style={styles.loading}>加载推荐中...</Text>;
  }

  if (!items.length) {
    return (
      <View style={styles.empty}>
        <Text>暂无合适人选，请稍后再试。</Text>
        <Button title="刷新" onPress={() => refetch()} />
      </View>
    );
  }

  return (
    <FlatList
      data={items}
      keyExtractor={(item) => item.user_id}
      renderItem={renderItem}
      refreshControl={<RefreshControl refreshing={isLoading} onRefresh={() => refetch()} />}
      contentContainerStyle={styles.list}
    />
  );
};

const styles = StyleSheet.create({
  list: { padding: 16 },
  card: { padding: 16, borderWidth: 1, borderRadius: 8, marginBottom: 12 },
  name: { fontSize: 18, fontWeight: '600' },
  empty: { flex: 1, justifyContent: 'center', alignItems: 'center', padding: 24, gap: 12 },
  loading: { padding: 24, textAlign: 'center' }
});
