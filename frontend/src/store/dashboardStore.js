import { create } from "zustand"

const useDashboardStore = create((set) => ({

  progress: [],

  unlockStatus: [],

  setProgress: (data) => set({

    progress: data,
  }),

  setUnlockStatus: (data) => set({

    unlockStatus: data,
  }),
}))

export default useDashboardStore