import { create } from "zustand"

const useConceptStore = create((set) => ({

  concept: null,

  loading: false,

  setConcept: (data) => set({

    concept: data,
  }),

  setLoading: (value) => set({

    loading: value,
  }),
}))

export default useConceptStore