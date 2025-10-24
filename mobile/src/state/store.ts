import create from 'zustand';

type AuthState = {
  token: string | null;
  setToken: (token: string | null) => void;
};

type ProfileState = {
  completed: boolean;
  markCompleted: () => void;
};

export const useAuthStore = create<AuthState>((set) => ({
  token: null,
  setToken: (token) => set({ token })
}));

export const useProfileStore = create<ProfileState>((set) => ({
  completed: false,
  markCompleted: () => set({ completed: true })
}));
