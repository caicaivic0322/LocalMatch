import create from 'zustand';
import AsyncStorage from '@react-native-async-storage/async-storage';

interface DiscoveryState {
  cache: any[];
  setCache: (items: any[]) => Promise<void>;
  clear: () => Promise<void>;
}

export const useDiscoveryStore = create<DiscoveryState>((set) => ({
  cache: [],
  setCache: async (items) => {
    await AsyncStorage.setItem('discovery-cache', JSON.stringify({ items, timestamp: Date.now() }));
    set({ cache: items });
  },
  clear: async () => {
    await AsyncStorage.removeItem('discovery-cache');
    set({ cache: [] });
  }
}));
