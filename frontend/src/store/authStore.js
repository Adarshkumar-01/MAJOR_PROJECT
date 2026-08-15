import { create } from "zustand"

const useAuthStore = create((set) => ({

  user: null,

  isAuthenticated: false,

  authLoading: true,

  login: (userData) => set({

    user: userData,

    isAuthenticated: true,
  }),

  logout: () => set({

    user: null,

    isAuthenticated: false,
  }),

  setAuthLoading: (value) => set({

    authLoading: value,
  }),

  restoreSession: (userData) => set({

    user: userData,

    isAuthenticated: true,

    authLoading: false,
  }),
}))

export default useAuthStore