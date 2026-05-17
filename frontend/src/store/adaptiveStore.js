import { create } from "zustand"

const useAdaptiveStore = create((set) => ({

  currentConcept: null,

  masteryScore: 0,

  nextAction: null,

  setConcept: (concept) => set({

    currentConcept: concept,
  }),

  setMastery: (score) => set({

    masteryScore: score,
  }),

  setNextAction: (action) => set({

    nextAction: action,
  }),
}))

export default useAdaptiveStore