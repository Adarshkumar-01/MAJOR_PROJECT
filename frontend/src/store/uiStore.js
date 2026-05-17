import { create } from "zustand"

const useUIStore = create((set) => ({

  isAIDrawerOpen: false,

  drawerContent: null,

  openDrawer: (content) => set({

    isAIDrawerOpen: true,

    drawerContent: content,
  }),

  closeDrawer: () => set({

    isAIDrawerOpen: false,

    drawerContent: null,
  }),
}))

export default useUIStore